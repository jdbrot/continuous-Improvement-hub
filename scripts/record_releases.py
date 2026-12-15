#!/usr/bin/env python3
"""Record approved resource editions after Pages deployment, without moving tags.

Uses only Python's standard library and a job-scoped GITHUB_TOKEN. The registry
controls which editions may be recorded. Existing tags/releases are verified and
left intact. This script never changes repository files or branch references.
"""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
API = 'https://api.github.com'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def edition_tree(commit, edition):
    paths = [f'dist/resources/v{edition}', f'resources/v{edition}']
    result = git('ls-tree', '-r', commit, '--', *paths)
    if not result:
        raise ValueError(f'Edition {edition} is absent at commit {commit}.')
    return result


class GitHub:
    def __init__(self, repository, token):
        self.base = f'/repos/{repository}'
        self.token = token

    def request(self, path, payload=None, allow_missing=False):
        headers = {
            'Accept': 'application/vnd.github+json',
            'Authorization': f'Bearer {self.token}',
            'X-GitHub-Api-Version': '2026-03-10',
            'User-Agent': 'continuous-improvement-hub-release-workflow',
        }
        data = None
        if payload is not None:
            data = json.dumps(payload).encode()
            headers['Content-Type'] = 'application/json'
        request = Request(API + self.base + path, data=data, headers=headers)
        try:
            with urlopen(request, timeout=30) as response:
                return json.load(response)
        except HTTPError as error:
            if error.code == 404 and allow_missing:
                return None
            # Never echo request headers, credentials, or a server response body.
            raise RuntimeError(f'GitHub returned HTTP {error.code} for {request.get_method()} {path}.') from None

    def tag_commit(self, tag):
        ref = self.request('/git/ref/tags/' + quote(tag, safe=''), allow_missing=True)
        if ref is None:
            return None
        obj = ref['object']
        for _ in range(6):
            if obj['type'] == 'commit':
                return obj['sha']
            if obj['type'] != 'tag':
                raise ValueError(f'Tag {tag} does not identify a commit.')
            obj = self.request('/git/tags/' + obj['sha'])['object']
        raise ValueError(f'Tag {tag} has an unsupported chain of annotated tags.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--commit', default=os.environ.get('GITHUB_SHA'))
    parser.add_argument('--dry-run', action='store_true', help='Validate local registry/notes and print the plan without network writes.')
    args = parser.parse_args()
    registry = json.loads((ROOT / 'resources/releases.json').read_text())
    repository = registry['repository']
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repository):
        raise ValueError('Invalid repository in release registry.')
    runtime_repository = os.environ.get('GITHUB_REPOSITORY')
    if runtime_repository and runtime_repository.casefold() != repository.casefold():
        raise ValueError('The release registry belongs to a different repository.')
    editions = registry['editions']
    if len({item['edition'] for item in editions}) != len(editions):
        raise ValueError('Duplicate editions in release registry.')
    if registry['current_edition'] not in {item['edition'] for item in editions}:
        raise ValueError('Current edition is not registered.')
    plans = []
    for item in editions:
        edition = item['edition']
        if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+', edition):
            raise ValueError(f'Invalid edition {edition}.')
        target = item['publication_commit']
        if target == 'current' and edition != registry['current_edition']:
            raise ValueError('Only the current edition may use the bootstrap publication commit.')
        if target != 'current' and not re.fullmatch(r'[0-9a-f]{40}', target):
            raise ValueError(f'Invalid publication commit for {edition}.')
        note_path = (ROOT / item['notes']).resolve()
        if not note_path.is_relative_to(ROOT / 'resources/release-notes'):
            raise ValueError('Release notes must remain inside resources/release-notes.')
        notes = note_path.read_text().strip()
        if not notes or not (ROOT / f'resources/v{edition}/manifest.json').is_file():
            raise ValueError(f'Missing notes or manifest for {edition}.')
        plans.append((edition, target, notes))
    if args.dry_run:
        for edition, target, _ in plans:
            print(f'Plan: resources-v{edition}, publication commit {target}; existing tags will never move.')
        return
    if not args.commit or not re.fullmatch(r'[0-9a-f]{40}', args.commit):
        raise ValueError('A full publication commit SHA is required.')
    if git('rev-parse', 'HEAD') != args.commit:
        raise ValueError('The checkout must match the successfully deployed commit.')
    token = os.environ.get('GITHUB_TOKEN')
    if not token:
        raise ValueError('GITHUB_TOKEN is required only for recording releases.')
    api = GitHub(repository, token)
    # Record the current edition first; older editions keep their original SHA.
    plans.sort(key=lambda plan: plan[0] != registry['current_edition'])
    for edition, requested_target, notes in plans:
        tag = f'resources-v{edition}'
        target = args.commit if requested_target == 'current' else requested_target
        expected_tree = edition_tree(args.commit, edition)
        if edition_tree(target, edition) != expected_tree:
            raise ValueError(f'Edition {edition} differs from its declared publication commit.')
        existing_commit = api.tag_commit(tag)
        if existing_commit:
            if requested_target != 'current' and existing_commit != target:
                raise ValueError(f'Existing tag {tag} points to another publication commit; refusing to move it.')
            if edition_tree(existing_commit, edition) != expected_tree:
                raise ValueError(f'Files for {edition} differ from its existing tag; publish a new edition.')
            target = existing_commit
        release = api.request('/releases/tags/' + quote(tag, safe=''), allow_missing=True)
        if release:
            if not existing_commit or release.get('draft') or release.get('prerelease'):
                raise ValueError(f'Existing release {tag} is not a published stable edition.')
            print(f'Preserved {tag}: {release["html_url"]}')
            continue
        release = api.request('/releases', {
            'tag_name': tag,
            'target_commitish': target,
            'name': f'Resource edition {edition}',
            'body': notes,
            'draft': False,
            'prerelease': False,
            'make_latest': 'true' if edition == registry['current_edition'] else 'false',
        })
        if api.tag_commit(tag) != target:
            raise ValueError(f'Published tag {tag} does not match the intended commit; manual review required.')
        print(f'Recorded {tag}: {release["html_url"]}')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        print(f'Release recording stopped: {error}', file=sys.stderr)
        raise SystemExit(1)
