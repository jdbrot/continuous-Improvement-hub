#!/usr/bin/env python3
"""Validate resource records, frozen editions, and the static hub using stdlib only.

The accessibility checks are structural checks, not a WCAG conformance audit.
No external URLs are fetched. Source files are never changed.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass, field
from datetime import date
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urljoin, urlsplit


SITE_URL = "https://jdbrot.github.io/continuous-Improvement-hub/"
INITIAL_EDITION_COMMIT = "dc0f94d2b96756f445a57fd579006e1032183fbe"
VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
EDITION_PATH = re.compile(r"^(?:dist/)?resources/(v[0-9]+\.[0-9]+\.[0-9]+)/")
FORMATS = {"pdf": ".pdf", "docx": ".docx", "markdown": ".md", "html": ".html"}
VOID = set("area base br col embed hr img input link meta param source track wbr".split())
ROOT_LINK = re.compile(r'''(\s(?:href|src|poster)\s*=\s*["'])/(?!/)''', re.I)


@dataclass
class Element:
    tag: str
    attrs: dict[str, str | None]
    line: int
    children: list[Element | str] = field(default_factory=list)
    parent_tag: str = ""

    def text(self) -> str:
        if self.attrs.get("aria-hidden") == "true" or "hidden" in self.attrs:
            return ""
        if self.tag == "img":
            return self.attrs.get("alt") or ""
        return " ".join(c if isinstance(c, str) else c.text() for c in self.children)


class Page(HTMLParser):
    def __init__(self, text: str):
        super().__init__(convert_charrefs=True)
        self.elements: list[Element] = []
        self.stack: list[Element] = []
        self.feed(text)
        self.close()
        self.ids = {e.attrs["id"]: e for e in self.elements if e.attrs.get("id")}

    def handle_starttag(self, tag, attrs):
        element = Element(tag, dict(attrs), self.getpos()[0], parent_tag=self.stack[-1].tag if self.stack else "")
        if self.stack:
            self.stack[-1].children.append(element)
        self.elements.append(element)
        if tag not in VOID:
            self.stack.append(element)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.stack.pop()

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, data):
        if self.stack:
            self.stack[-1].children.append(data)

    def name(self, element: Element) -> str:
        if element.attrs.get("aria-hidden") == "true" or "hidden" in element.attrs:
            return ""
        if element.attrs.get("aria-labelledby"):
            return " ".join(self.ids[i].text() for i in element.attrs["aria-labelledby"].split() if i in self.ids).strip()
        return (element.attrs.get("aria-label") or element.text()).strip()


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if result.returncode:
        raise ValueError(result.stderr.strip() or f"git {' '.join(args)} failed")
    return result.stdout


def frozen_against(repo: Path, ref: str, only_edition: str | None = None) -> list[str]:
    """Compare current bytes and file membership with editions present at ref."""
    errors = []
    tree = git(repo, "ls-tree", "-r", "-z", "--full-tree", ref, "--", "resources", "dist/resources")
    original = {}
    for entry in tree.split("\0"):
        if not entry:
            continue
        metadata, path = entry.split("\t", 1)
        match = EDITION_PATH.match(path)
        if match and (only_edition is None or match[1] == only_edition):
            original[path] = metadata.split()[2]
    if only_edition and not original:
        return [f"Frozen edition {only_edition} has no files at {ref}."]
    editions = {EDITION_PATH.match(p)[1] for p in original}
    current = set()
    for edition in editions:
        for directory in (repo / "resources" / edition, repo / "dist/resources" / edition):
            if directory.exists():
                current.update(p.relative_to(repo).as_posix() for p in directory.rglob("*") if p.is_file() or p.is_symlink())
    for path in sorted(set(original) - current):
        errors.append(f"Frozen edition file removed: {path} (baseline {ref}).")
    for path in sorted(current - set(original)):
        errors.append(f"File added to a frozen edition: {path}; create a new edition instead.")
    algorithm = git(repo, "rev-parse", "--show-object-format").strip()
    for path in sorted(current & set(original)):
        file = repo / path
        if file.is_symlink():
            errors.append(f"Frozen edition file became a symbolic link: {path}.")
            continue
        data = file.read_bytes()
        digest = hashlib.new(algorithm, b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        if digest != original[path]:
            errors.append(f"Frozen edition file changed: {path} (baseline {ref}); create a new edition instead.")
    return errors


def validate_frozen(repo: Path, base_ref: str) -> list[str]:
    errors = []
    baselines = [(INITIAL_EDITION_COMMIT, "v1.0.0"), (base_ref, None)]
    for tag in git(repo, "tag", "--list", "resources-v*").splitlines():
        edition = tag.removeprefix("resources-")
        if VERSION.fullmatch(edition.removeprefix("v")):
            baselines.append((f"refs/tags/{tag}", edition))
    for ref, edition in dict.fromkeys(baselines):
        try:
            errors.extend(frozen_against(repo, ref, edition))
        except (ValueError, OSError) as exc:
            errors.append(f"Cannot verify frozen editions against {ref}: {exc}. Fetch the full Git history and tags.")
    return list(dict.fromkeys(errors))


def safe_file(repo: Path, value: object, prefix: str) -> Path:
    if not isinstance(value, str) or "\\" in value:
        raise ValueError("repository_path must be a relative POSIX path")
    parts = PurePosixPath(value).parts
    if value.startswith("/") or ".." in parts or "." in value.split("/") or "//" in value or not value.startswith(prefix):
        raise ValueError(f"repository_path must stay under {prefix}")
    path = repo / value
    if any(repo.joinpath(*parts[:i]).is_symlink() for i in range(1, len(parts) + 1)) or not path.resolve().is_relative_to(repo.resolve()):
        raise ValueError("repository_path must not escape the repository or use a symbolic link")
    if not path.is_file():
        raise ValueError("file is missing")
    return path


def validate_manifests(repo: Path, site_url: str = SITE_URL) -> tuple[list[str], int, int]:
    errors = []
    manifests = sorted((repo / "resources").glob("v*/manifest.json"))
    if not manifests:
        return ["No resource edition manifests found."], 0, 0
    known = {p.parent.name for p in manifests}
    for root in (repo / "resources", repo / "dist/resources"):
        for directory in root.glob("v*"):
            if directory.is_dir() and not VERSION.fullmatch(directory.name.removeprefix("v")):
                errors.append(f"Invalid edition directory: {directory.relative_to(repo)}; use vX.Y.Z.")
            elif directory.is_dir() and directory.name not in known:
                errors.append(f"Edition {directory.name} has files but no manifest.")
    total_files = 0
    for manifest in manifests:
        location = manifest.relative_to(repo).as_posix()
        try:
            data = json.loads(manifest.read_text(encoding="utf-8"))
            edition = data["edition"]
            if not isinstance(edition, str) or not VERSION.fullmatch(edition) or manifest.parent.name != "v" + edition:
                raise ValueError("edition must match the vX.Y.Z directory")
            if data.get("schema_version") != 1:
                raise ValueError("unsupported or missing schema_version")
            date.fromisoformat(data["published_on"])
            resources = data["resources"]
            if not isinstance(resources, list) or not resources:
                raise ValueError("resources must be a nonempty list")
        except (ValueError, TypeError, KeyError, OSError) as exc:
            errors.append(f"{location}: invalid manifest: {exc}.")
            continue
        derived = data.get("derived_from")
        if derived is not None:
            try:
                previous = derived["edition"]
                if not VERSION.fullmatch(previous) or previous == edition:
                    raise ValueError("derived_from must identify a different edition")
                previous_path = f"resources/v{previous}/manifest.json"
                if derived.get("manifest_path") != previous_path:
                    raise ValueError("derived_from manifest_path does not match its edition")
                previous_file = safe_file(repo, previous_path, f"resources/v{previous}/")
                if hashlib.sha256(previous_file.read_bytes()).hexdigest() != derived.get("manifest_sha256"):
                    raise ValueError("derived_from manifest_sha256 does not match the recorded source edition")
            except (ValueError, TypeError, KeyError, OSError) as exc:
                errors.append(f"{location}: invalid source-edition record: {exc}.")
        expected = set()
        ids = set()
        formats = Counter()
        for resource in resources:
            identifier = resource.get("id") if isinstance(resource, dict) else None
            if not isinstance(identifier, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", identifier) or identifier in ids:
                errors.append(f"{location}: missing, invalid, or duplicate resource id {identifier!r}.")
                continue
            ids.add(identifier)
            files = resource.get("files")
            if not isinstance(files, list) or not files:
                errors.append(f"{location}: {identifier} has no file records.")
                continue
            seen_formats = set()
            for entry in files:
                if not isinstance(entry, dict):
                    errors.append(f"{location}: {identifier} has an invalid file record.")
                    continue
                fmt, path = entry.get("format"), entry.get("repository_path")
                label = f"{location}: {identifier} / {fmt}"
                if fmt not in FORMATS or fmt in seen_formats:
                    errors.append(f"{label}: unsupported or duplicate format.")
                    continue
                seen_formats.add(fmt)
                formats[fmt] += 1
                prefix = f"resources/v{edition}/text/" if fmt == "markdown" else f"dist/resources/v{edition}/"
                try:
                    file = safe_file(repo, path, prefix)
                    if file.suffix != FORMATS[fmt]:
                        raise ValueError("file extension does not match format")
                    if path in expected:
                        raise ValueError("file is listed more than once")
                    expected.add(path)
                    content = file.read_bytes()
                    if type(entry.get("bytes")) is not int or entry["bytes"] != len(content):
                        errors.append(f"{label}: bytes does not match {path}.")
                    if entry.get("sha256") != hashlib.sha256(content).hexdigest():
                        errors.append(f"{label}: sha256 does not match {path}.")
                    if fmt != "markdown":
                        wanted_url = site_url.rstrip("/") + "/" + path.removeprefix("dist/")
                        if entry.get("public_url") != wanted_url:
                            errors.append(f"{label}: public_url must be {wanted_url}.")
                    total_files += 1
                except (ValueError, TypeError, OSError) as exc:
                    errors.append(f"{label}: {path!r}: {exc}.")
        counts = data.get("counts")
        wanted_counts = {"resources": len(resources), **{fmt: formats[fmt] for fmt in set(formats) | {"pdf", "docx", "markdown"}}}
        if not isinstance(counts, dict) or any(type(value) is not int for value in counts.values()) or counts != wanted_counts:
            errors.append(f"{location}: counts must be {json.dumps(wanted_counts, sort_keys=True)}.")
        actual = set()
        for root in (repo / "resources" / ("v" + edition), repo / "dist/resources" / ("v" + edition)):
            actual.update(p.relative_to(repo).as_posix() for p in root.rglob("*") if p.is_file() or p.is_symlink())
        actual.discard(location)
        for path in sorted(actual - expected):
            errors.append(f"{location}: edition file is not correctly recorded: {path}.")
        for path in sorted(expected - actual):
            errors.append(f"{location}: recorded file is missing: {path}.")
    return errors, len(manifests), total_files


def local_target(value: str, relative: str, site_url: str, source: bool) -> tuple[str, str] | None:
    """Resolve a URL as the deployed browser would, keeping it inside the hub."""
    value = value.strip()
    if not value or "\\" in value:
        raise ValueError("empty URL or backslash in URL")
    parsed = urlsplit(value)
    if parsed.scheme in {"mailto", "tel", "data"}:
        return None
    if parsed.scheme and parsed.scheme not in {"http", "https"}:
        raise ValueError(f"unsupported URL scheme {parsed.scheme}")
    base = urlsplit(site_url)
    prefix = base.path.rstrip("/") + "/"
    current = relative.removesuffix("index.html") if PurePosixPath(relative).name == "index.html" else relative
    # Source root links work on Sites; the prepared Pages copy must use its prefix.
    if source and value.startswith("/") and not value.startswith("//") and not parsed.path.startswith(prefix):
        value = prefix + value.lstrip("/")
    resolved = urlsplit(urljoin(site_url, current))
    resolved = urlsplit(urljoin(resolved.geturl(), value))
    if resolved.netloc.lower() != base.netloc.lower():
        return None
    decoded = unquote(resolved.path)
    path = posixpath.normpath(decoded)
    if decoded.endswith("/"):
        path += "/"
    if not path.startswith(prefix):
        raise ValueError(f"URL escapes the GitHub Pages project prefix {prefix}")
    return path[len(prefix):], unquote(resolved.fragment)


def accessibility(page: Page, relative: str) -> list[str]:
    errors = []
    html = [e for e in page.elements if e.tag == "html"]
    if len(html) != 1 or not re.fullmatch(r"[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*", html[0].attrs.get("lang") or ""):
        errors.append(f"{relative}: provide a document language on html.")
    titles = [e for e in page.elements if e.tag == "title" and e.parent_tag == "head"]
    if len(titles) != 1 or not titles[0].text().strip():
        errors.append(f"{relative}: provide one nonempty page title.")
    h1 = [e for e in page.elements if e.tag == "h1"]
    if len(h1) != 1 or not h1[0].text().strip():
        errors.append(f"{relative}: provide one nonempty H1.")
    mains = [e for e in page.elements if e.tag == "main" or e.attrs.get("role") == "main"]
    if len(mains) != 1:
        errors.append(f"{relative}: provide one main landmark.")
    main_ids = {e.attrs.get("id") for e in mains if e.attrs.get("id")}
    skips = [e for e in page.elements if e.tag == "a" and "skip-link" in (e.attrs.get("class") or "").split()]
    if not any((e.attrs.get("href") or "").startswith("#") and unquote(e.attrs["href"][1:]) in main_ids and page.name(e) and page.elements.index(e) < page.elements.index(mains[0]) for e in skips):
        errors.append(f"{relative}: provide a named skip-link before main, targeting its id.")
    ids = Counter(e.attrs["id"] for e in page.elements if e.attrs.get("id"))
    for identifier, count in ids.items():
        if count > 1:
            errors.append(f"{relative}: duplicate id {identifier!r}.")
    for element in page.elements:
        where = f"{relative}:{element.line}"
        if element.tag == "base":
            errors.append(f"{where}: base elements are unsupported; use explicit project-compatible links.")
        if element.tag == "img" and "alt" not in element.attrs:
            errors.append(f"{where}: image is missing alt (use empty alt only for decoration).")
        if (element.tag == "a" and "href" in element.attrs) or element.tag == "button":
            if not page.name(element):
                errors.append(f"{where}: {element.tag} has no accessible name.")
        for attribute in ("aria-labelledby", "aria-describedby"):
            for identifier in (element.attrs.get(attribute) or "").split():
                if identifier not in page.ids:
                    errors.append(f"{where}: {attribute} refers to missing id {identifier!r}.")
    return errors


def validate_site(site: Path, site_url: str = SITE_URL, source: bool = True) -> tuple[list[str], int, int]:
    errors = []
    pages = {}
    references = []
    for path in site.rglob("*"):
        if path.is_symlink():
            errors.append(f"{path.relative_to(site)}: symbolic links are not supported in the published site.")
    for path in sorted(site.rglob("*.html")):
        if path.is_symlink():
            continue
        relative = path.relative_to(site).as_posix()
        try:
            page = Page(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(f"{relative}: could not parse HTML: {exc}.")
            continue
        pages[relative] = page
        errors.extend(accessibility(page, relative))
        for element in page.elements:
            for attribute in ("href", "src", "poster"):
                if attribute in element.attrs:
                    references.append((relative, element.line, element.attrs[attribute] or ""))
            if element.attrs.get("srcset"):
                for candidate in element.attrs["srcset"].split(","):
                    if candidate.strip():
                        references.append((relative, element.line, candidate.split()[0]))
    if "index.html" not in pages:
        errors.append("The hub homepage is missing from the site directory.")
    for path in sorted(site.rglob("*.css")):
        if path.is_symlink():
            continue
        relative = path.relative_to(site).as_posix()
        content = path.read_text(encoding="utf-8")
        for match in re.finditer(r'''url\(\s*["']?([^\s"')]+)["']?\s*\)|@import\s+["']([^"']+)["']''', content):
            references.append((relative, content[:match.start()].count("\n") + 1, match[1] or match[2]))
    local_count = 0
    for relative, line, value in references:
        where = f"{relative}:{line} ({value})"
        try:
            resolved = local_target(value, relative, site_url, source)
            if resolved is None:
                continue
            local_count += 1
            name, anchor = resolved
            target = site / name
            if target.is_dir() or name.endswith("/") or not name:
                target /= "index.html"
            if not target.resolve().is_relative_to(site.resolve()) or target.is_symlink() or not target.is_file():
                raise ValueError("local target does not exist inside the published site")
            target_name = target.relative_to(site).as_posix()
            if anchor and target.suffix == ".html":
                if target_name not in pages or anchor not in pages[target_name].ids:
                    raise ValueError(f"missing HTML anchor #{anchor} in {target_name}")
        except (ValueError, OSError) as exc:
            errors.append(f"{where}: {exc}.")
    return errors, len(pages), local_count


def prepare_site(source: Path, output: Path) -> None:
    if output.exists():
        raise ValueError(f"Prepared-site directory already exists: {output}; choose a new directory.")
    if output.resolve().is_relative_to(source.resolve()):
        raise ValueError("Prepared site must be outside the source directory.")
    shutil.copytree(source, output)
    for page in output.rglob("*.html"):
        depth = len(page.parent.relative_to(output).parts)
        prefix = "../" * depth or "./"
        text = page.read_text(encoding="utf-8")
        page.write_text(ROOT_LINK.sub(lambda match: match[1] + prefix, text), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--base-ref", default="HEAD", help="Git base before the proposed change; defaults to HEAD for uncommitted local work.")
    parser.add_argument("--prepare-site", type=Path, help="Keep the validated Pages copy in this new directory; otherwise use a temporary directory.")
    args = parser.parse_args()
    repo = args.repo.resolve()
    try:
        errors = validate_frozen(repo, args.base_ref)
        manifest_errors, edition_count, resource_files = validate_manifests(repo)
        errors.extend(manifest_errors)
        site_errors, page_count, links = validate_site(repo / "dist")
        errors.extend(site_errors)
        if not errors:
            with tempfile.TemporaryDirectory(prefix="ci-hub-validation-") as temporary:
                output = args.prepare_site.resolve() if args.prepare_site else Path(temporary) / "site"
                prepare_site(repo / "dist", output)
                prepared_errors, _, _ = validate_site(output, source=False)
                errors.extend("Prepared Pages copy: " + error for error in prepared_errors)
        if errors:
            for error in dict.fromkeys(errors):
                print("ERROR:", error, file=sys.stderr)
            print(f"Validation failed with {len(set(errors))} problem(s).", file=sys.stderr)
            return 1
        print(f"Validated {edition_count} edition(s), {resource_files} recorded files, {page_count} HTML pages, and {links} local references.")
        print("Frozen editions, manifest integrity, prepared Pages paths, and baseline accessibility structure passed.")
        print("Manual accessibility and document review are still required; external URL availability was not tested.")
        return 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
