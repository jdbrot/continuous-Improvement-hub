# Resource editions

The [public resource index](https://jdbrot.github.io/continuous-Improvement-hub/resources/) provides the published downloads. Google Docs remain the working masters; this directory records the editions made available to readers and supports review of changes between editions. There is no automatic synchronization.

## Edition 1.0.0

Published **December 14, 2026**, from 13 Google Docs whose recorded source-modified dates are November 11, 2026. The [manifest](v1.0.0/manifest.json) records individual source URLs, dates, file hashes, and publication adjustments. The [change log](../CHANGELOG.md) summarizes the edition.

| Resource type | PDFs | Editable Word files | Text snapshots |
| --- | ---: | ---: | ---: |
| Four-tools overview | 1 | 0 | 1 |
| Field guides | 4 | 0 | 4 |
| Templates | 4 | 4 | 0 |
| Checklists | 4 | 4 | 4 |
| Total | 13 | 8 | 9 |

The files serve different purposes:

- [PDF and Word downloads](../dist/resources/v1.0.0/) are published by GitHub Pages. PDFs preserve the full resource layout, figures, and notices. Word copies allow readers to use and adapt templates and checklists.
- [Text snapshots](v1.0.0/text/) make the overview, guides, and checklists readable in the repository and help reviewers compare wording. They include source and edition information; use the PDFs for complete formatting and original notices.
- The [manifest](v1.0.0/manifest.json) connects each published file to its source and records the edition’s precise publication changes. It does not import Google Docs revision history.

The [source inventory](../SOURCES.md) links to the working Google Docs. The foundational continuous improvement paper remains a separate, self-contained publication.

In edition 1.0.0, the overview and field-guide companion links point to the GitHub Pages hub, and the checklist template links point to the matching versioned Word files. Original link labels and resource wording are preserved. Word templates are unchanged exports; Word checklist corrections affect only hyperlink relationship targets. The manifest and change log record these corrections and the PDF/Markdown formatting repairs.

## Prepare the next approved edition

1. Finalize the intended resource changes in the working Google Docs. Identify which resources changed and why; retain attribution, license notices, and the distinction between illustrative examples and evidence from actual implementations.
2. Choose a new edition directory, such as `v1.1.0`. Export the approved PDFs and editable Word copies into `dist/resources/v1.1.0/`. Keep previous published editions available.
3. Prepare text snapshots in `resources/v1.1.0/text/` where they preserve the resource meaningfully. Check wording, tables, document links, and any figures against the sources. Add the edition, source, attribution, and PDF references.
4. Create the edition manifest with source URLs, source-modified dates, export/publication dates, file paths, hashes, and any link or formatting corrections made after export. Record substantive resource changes and publication adjustments separately in `CHANGELOG.md`.
5. Update `dist/resources/index.html` and affected hub pages to the approved edition. From the repository root, preview with `node preview.mjs`, open every new download, and check that tables, figures, editable areas, and license notices are readable and complete.
6. Merge the approved changes to `main`. Changes under `dist/` start the GitHub Pages workflow. Confirm that the workflow succeeded and verify the public index and downloads before announcing the edition.

Documentation, manifest, and text-snapshot changes outside `dist/` do not by themselves update the public site. Publishing a GitHub edition also does not update the working Google Docs or the separately hosted ChatGPT Sites edition.
