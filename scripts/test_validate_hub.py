"""Small regression fixtures for publication failures that must not be missed."""

from pathlib import Path
import hashlib
import json
import subprocess
import tempfile
import unittest

from validate_hub import SITE_URL, frozen_against, local_target, prepare_site, validate_manifests, validate_site


HTML = '''<!doctype html><html lang="en"><head><title>Example</title></head>
<body><a class="skip-link" href="#main">Skip to content</a><main id="main">
<h1>Example</h1>{body}</main></body></html>'''


class PublicationChecks(unittest.TestCase):
    def test_prepared_links_stay_in_project_and_source_is_unchanged(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            site = root / "dist"
            (site / "about").mkdir(parents=True)
            (site / "index.html").write_text(HTML.format(body='<a href="/about/#details">About</a>'))
            (site / "about/index.html").write_text(HTML.format(body='<h2 id="details">Details</h2><a href="/">Home</a>'))
            original = (site / "index.html").read_bytes()
            self.assertEqual(validate_site(site)[0], [])
            prepare_site(site, root / "prepared")
            self.assertEqual(validate_site(root / "prepared", source=False)[0], [])
            self.assertEqual((site / "index.html").read_bytes(), original)
            with self.assertRaisesRegex(ValueError, "project prefix"):
                local_target("/about/", "index.html", SITE_URL, source=False)

    def test_encoded_parent_paths_cannot_escape_project(self):
        for value in ("../other-project/", "/%2e%2e/other-project/", "https://jdbrot.github.io/other-project/"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "project prefix"):
                local_target(value, "index.html", SITE_URL, source=True)

    def test_missing_anchor_and_unnamed_image_link_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            site = Path(temporary)
            (site / "image.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
            body = '<a href="#missing"><img src="image.svg" alt=""></a><img src="image.svg" alt="">'
            (site / "index.html").write_text(HTML.format(body=body))
            errors = validate_site(site)[0]
            self.assertTrue(any("missing HTML anchor" in e for e in errors))
            self.assertEqual(sum("no accessible name" in e for e in errors), 1)
            self.assertFalse(any("missing alt" in e for e in errors))

    def test_manifest_detects_changed_bytes_unlisted_files_and_escaped_path(self):
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary)
            resource = repo / "dist/resources/v1.0.0/example.pdf"
            resource.parent.mkdir(parents=True)
            resource.write_bytes(b"example fixture")
            manifest = repo / "resources/v1.0.0/manifest.json"
            manifest.parent.mkdir(parents=True)
            record = {"format": "pdf", "repository_path": "dist/resources/v1.0.0/example.pdf", "bytes": resource.stat().st_size,
                      "sha256": hashlib.sha256(resource.read_bytes()).hexdigest(), "public_url": SITE_URL + "resources/v1.0.0/example.pdf"}
            data = {"schema_version": 1, "edition": "1.0.0", "published_on": "2026-12-14", "counts": {"resources": 1, "pdf": 1, "docx": 0, "markdown": 0},
                    "resources": [{"id": "example", "files": [record]}]}
            manifest.write_text(json.dumps(data))
            self.assertEqual(validate_manifests(repo)[0], [])
            resource.write_bytes(b"changed bytes")
            errors = validate_manifests(repo)[0]
            self.assertTrue(any("sha256" in e for e in errors))
            self.assertTrue(any("bytes does not match" in e for e in errors))
            (resource.parent / "unlisted.pdf").write_bytes(b"extra")
            self.assertTrue(any("not correctly recorded" in e for e in validate_manifests(repo)[0]))
            record["repository_path"] = "dist/resources/v1.0.0/../v2.0.0/example.pdf"
            manifest.write_text(json.dumps(data))
            self.assertTrue(any("must stay under" in e for e in validate_manifests(repo)[0]))

    def test_new_editions_are_allowed_but_existing_editions_are_frozen(self):
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary)
            subprocess.run(["git", "init", "-q", str(repo)], check=True)
            old = repo / "dist/resources/v1.0.0/example.pdf"
            old.parent.mkdir(parents=True)
            old.write_bytes(b"published")
            subprocess.run(["git", "-C", str(repo), "add", "."], check=True)
            subprocess.run(["git", "-C", str(repo), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "Published fixture"], check=True)
            new = repo / "dist/resources/v1.0.1/example.pdf"
            new.parent.mkdir(parents=True)
            new.write_bytes(b"new edition")
            self.assertEqual(frozen_against(repo, "HEAD"), [])
            old.write_bytes(b"changed")
            self.assertTrue(any("file changed" in e for e in frozen_against(repo, "HEAD")))
            old.write_bytes(b"published")
            (old.parent / "extra.pdf").write_bytes(b"extra")
            self.assertTrue(any("added to a frozen edition" in e for e in frozen_against(repo, "HEAD")))
            old.unlink()
            self.assertTrue(any("file removed" in e for e in frozen_against(repo, "HEAD")))


if __name__ == "__main__":
    unittest.main()
