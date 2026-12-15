# Resource editions

The [public resource index](https://jdbrot.github.io/continuous-Improvement-hub/resources/) provides the published downloads. Google Docs remain the working masters; this directory records the editions made available to readers and supports review of changes between editions. There is no automatic synchronization.

## Available editions

| Edition | Publication date | Files and records |
| --- | --- | --- |
| **1.0.1 — current** | December 15, 2026 | [PDF and Word files](../dist/resources/v1.0.1/), [manifest](v1.0.1/manifest.json), [text snapshots](v1.0.1/text/) |
| **1.0.0** | December 14, 2026 | [Preserved PDF and Word files](../dist/resources/v1.0.0/), [manifest](v1.0.0/manifest.json), [text snapshots](v1.0.0/text/) |

Each edition is a complete collection with these formats:

| Resource type | PDFs | Editable Word files | Text snapshots |
| --- | ---: | ---: | ---: |
| Four-tools overview | 1 | 0 | 1 |
| Field guides | 4 | 0 | 4 |
| Templates | 4 | 4 | 0 |
| Checklists | 4 | 4 | 4 |
| Total | 13 | 8 | 9 |

The files serve different purposes:

- [Current PDF and Word downloads](../dist/resources/v1.0.1/) are published by GitHub Pages. PDFs preserve the full resource layout, figures, and notices. Word copies allow readers to use and adapt templates and checklists.
- [Current text snapshots](v1.0.1/text/) make the overview, guides, and checklists readable in the repository and help reviewers compare wording. They include source and edition information; use the PDFs for complete formatting and original notices.
- The [current manifest](v1.0.1/manifest.json) connects each published file to its source and records the edition’s precise publication changes. It does not import Google Docs revision history.

The [source inventory](../SOURCES.md) links to the working Google Docs. The foundational continuous improvement paper remains a separate, self-contained publication.

Edition **1.0.0** came from 13 Google Docs whose recorded source-modified dates are November 11, 2026. Its overview and field-guide companion links point to the GitHub Pages hub, and checklist template links point to the matching versioned Word files. Original link labels and resource wording are preserved. Word templates are unchanged exports; Word checklist corrections affect only hyperlink relationship targets. Its manifest and the [change log](../CHANGELOG.md) record those corrections and the PDF/Markdown formatting repairs.

Edition **1.0.1** is derived from the preserved 1.0.0 files. It adds descriptive Word document titles and marks reviewed data-table header rows, updates checklist template links to the new edition, and updates the text snapshots' edition references. Resource wording and rendered layouts are unchanged. No new Google export or working-document edit was made. Its manifest records the structural checks, visual comparisons, and remaining accessibility-review limits. These improvements do not establish accessibility conformance.

The [versioning policy](../docs/VERSIONING.md) explains patch, minor, and major changes, publication tags, and the review gates. The old editions remain available even when the public index points to a newer one.

## Prepare the next approved edition

1. Identify the approved changes and their sources. Make substantive resource revisions in the working Google Docs. A publication-only correction may derive from a previous edition; record that explicitly. Retain attribution, license notices, and the distinction between illustrative examples and evidence from actual implementations.
2. Choose the next unused number using the versioning policy: after edition 1.0.1, for example, use `1.0.2` for a patch, `1.1.0` for compatible additions, or `2.0.0` for a substantial change in approach. Prepare the complete new collection under `dist/resources/vX.Y.Z/`. Keep every file in earlier editions unchanged.
3. Prepare text snapshots under `resources/vX.Y.Z/text/` where they preserve the resource meaningfully. Check wording, tables, document links, and figures against the approved sources. Add edition, source, attribution, and PDF references.
4. Create the manifest with source URLs, source-modified dates, export/publication dates, paths, sizes, hashes, and any post-export corrections. Record the source edition when carrying files forward. Record substantive changes, publication adjustments, and review limits in `CHANGELOG.md` and the release notes.
5. Update `dist/resources/index.html` and affected hub pages. Run `python3 scripts/validate_hub.py --base-ref HEAD` for uncommitted work, or use the commit before the proposed work for a committed branch. Preview with `node preview.mjs`; open every new download and complete the manual accessibility and document checks in the versioning policy.
6. Add the approved edition and its release-note path to `resources/releases.json`. Keep older publication commits explicit. The current edition may use `current` only to bootstrap its first Release; retain the deployed SHA and pin it if recording must be retried. Existing tags are never moved.
7. Obtain project-owner review and merge the approved changes to `main`. Validation must pass before Pages deployment. The release-recording job runs after a successful deployment. Confirm the workflow, live index and downloads, publication tag, and GitHub Release before announcing the edition.

Changes to `dist/`, versioned resource records, scripts, or the publishing/validation workflows trigger validation and publication on `main`. General documentation edits do not. Only the prepared `dist/` copy is served on GitHub Pages; manifests and text snapshots remain readable in the repository. Publishing a GitHub edition does not update the working Google Docs or the separately hosted ChatGPT Sites edition.
