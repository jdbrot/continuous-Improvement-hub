# Change log

This log records published resource editions and changes that affect how readers receive them. Source details and file hashes are recorded in each edition’s manifest.

## Resource edition 1.0.1 — December 15, 2026

Prepared a maintenance edition from the published 1.0.0 files. The original edition and its download addresses remain unchanged. No substantive resource wording or Google Docs working master was revised.

### Document accessibility corrections

- Designated the first row of 18 reviewed multicolumn data tables as a header in the eight editable Word documents. The 12 single-column entry areas retain their existing structure.
- Added descriptive document-title metadata to all eight Word documents.
- Updated the four checklists' template links in PDF, Word, and Markdown copies to the matching edition 1.0.1 Word files.
- Updated text-snapshot edition references and recorded prior-edition hashes and precise corrections in the [new manifest](resources/v1.0.1/manifest.json).
- Verified unchanged Word body text, styles, images, and alternative text. All 16 rendered Word pages and all 30 PDF pages retained the previous edition's appearance in the comparison renders. Nine PDFs are byte-identical; the four checklist PDFs differ only for their updated link annotations and file serialization.

These structural and visual checks do not establish full accessibility conformance. See the [accessibility record](docs/ACCESSIBILITY.md) for the completed checks and remaining assistive-technology work.

### Website, transparency, and publication

- Added an [About this site](https://jdbrot.github.io/continuous-Improvement-hub/about/) page, an explicit ChatGPT Astra 6.3 design/development disclosure, GitHub hosting information, and links to the supporting records.
- Added canonical GitHub Pages addresses and identified PDF format on five older external-document links.
- Added current-site notices and the expanded AI disclosure to all six pages of the earlier ChatGPT Sites edition, published as Sites version 16.
- Published the current-hub banner and AI/GitHub footer disclosure on the original Google Site and verified them across all seven published pages; see the [migration record](docs/MIGRATION.md).
- Documented patch, minor, and major resource-edition rules. Created and verified the `resources-v1.0.1` tag and GitHub Release. Completed and verified the historical `resources-v1.0.0` tag and Release through the signed-in repository owner's session after GitHub refused the automated creation request. Both tags identify their original publication commits, and edition 1.0.1 remains the latest Release.
- Pinned edition 1.0.1 in the release registry to its verified publication commit, closing the temporary `current` bootstrap.
- Added validation for internal links, local assets and anchors, basic HTML accessibility structure, edition manifests and fingerprints, and preservation of older editions. Publication now runs these checks before deployment; pull requests validate without deploying.
- Added a release-recording job after successful Pages deployment. It records approved resource editions and preserves existing tags and Releases.

## Resource edition 1.0.0 — December 14, 2026

Established the first versioned resource edition in this repository, using the 13 working Google Docs last modified on November 11, 2026. The publication date identifies this edition, rather than a new date of authorship or substantive revision.

### Published files

- 13 PDFs: the overview and four sets of field guides, templates, and checklists.
- 8 editable Word documents: the four templates and four checklists.
- 9 Markdown text snapshots: the overview, four field guides, and four checklists.
- A [public resource index](https://jdbrot.github.io/continuous-Improvement-hub/resources/) and an [edition manifest](resources/v1.0.0/manifest.json) connecting the files to their sources and recording their hashes and publication adjustments.

### Publication adjustments

- Updated the five companion-site hyperlinks in the overview and four field-guide PDFs and text snapshots from `ci-resource-hub-prototype-jdb.jmdbrot.chatgpt.site` to the matching pages on the GitHub Pages hub. Visible link labels and resource wording were preserved.
- Updated the four checklists’ template links in their PDF, Word, and text copies to the matching edition 1.0.0 editable Word files. The original link labels were preserved. Word checklist changes are limited to hyperlink relationship targets; document content, layout, and other package parts are unchanged.
- Repositioned the Creative Commons license graphics on page 2 of the Theory of Action, Implementation Planning, and Evaluation Planning field-guide PDFs to correct overlap or clipping in the direct exports.
- Restored line breaks between the three outcome examples in the Logic Model Field Guide’s Markdown table. Google’s native export had placed them on one line; wording was preserved.
- Added edition, source, attribution, and PDF references to the text snapshots so they can be used for review and comparison.

The working Google Docs were not changed for this edition. The four Word templates are byte-for-byte native exports; the four Word checklists have only the link corrections described above. Google Docs revision history has not been imported; future resource changes will be visible through subsequent published editions.

## Earlier website source baseline

The repository preserves 15 original website source commits from November 2 through November 19, 2026. Commit `3b74d18b4da179f86cabaa3b3d1a1f72eebec33a` corresponds to ChatGPT Sites version 15, published November 19, 2026. See [Sources](SOURCES.md) for the baseline inventory and [README](README.md#publication-and-source-history) for the GitHub Pages publishing process.
