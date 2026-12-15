# Contributing to Continuous Improvement Resources

Feedback from educators, researchers, and partners can help improve the hub’s clarity, accuracy, accessibility, and usefulness.

## Suggest a change

Open an [issue](https://github.com/jdbrot/continuous-Improvement-hub/issues) identifying the affected page or resource, the concern, and your suggested improvement. For a published download, include its edition and filename. Include a supporting source when proposing a factual or substantive change. You may also submit a focused pull request with a short explanation, or use the contact link in the live site’s footer.

## Preserve the content’s purpose

Keep these distinctions clear:

- A **theory of action** explains the strategy, expected changes, and reasoning connecting them.
- A **logic model** maps resources, activities, outputs, and outcomes.
- An **implementation plan** assigns work, responsibilities, resources, timing, and monitoring routines.
- **Evaluation planning** connects meaningful questions with evidence and its use in learning and decisions.

Use plain language and “partners.” Identify assumptions and support evaluative claims. Label invented examples as illustrative, identify adaptations, and describe actual implementations and their evidence accurately. A plausible example does not establish effectiveness.

The 13 Google Docs are the working masters for the companion resources. GitHub holds the published editions. Identify when a proposal requires a change to a working document and a new resource edition; editing an HTML page or text snapshot does not update the Google Doc, PDF, or Word copy. Preserve the paper’s ability to stand on its own.

Retain existing attribution, licensing notices, and the disclosure of generative AI assistance. Flag proposed changes to those statements for review.

## Check your revision

The current site uses static HTML and CSS in `dist/`. From the repository root, run `node preview.mjs` and open <http://127.0.0.1:4173/>. No dependency installation is required. Before submitting uncommitted changes, run:

```sh
python3 scripts/validate_hub.py --base-ref HEAD
```

For already committed branch changes, replace `HEAD` with the commit before the proposed work. The validator checks resource manifests and frozen editions, internal links and assets, basic accessibility structure, and a prepared copy at the GitHub Pages project address. It does not change the source. See [Versions and publication](docs/VERSIONING.md) for the checks and their limits.

Manual review remains necessary before approval: check affected links, navigation, heading order, keyboard access and visible focus, skip-link behavior, readable contrast, useful alternative text, zoom, and layout on narrow screens. Check changed pages with assistive technology where possible. Describe what you checked and any limitations in your proposal; an automated pass is not an accessibility conformance finding.

For resource editions, compare wording, tables, links, and figures with the approved sources. Open the PDFs and editable Word files to check that content and license notices are readable and complete. Review PDF reading order and table structure, and Word headings, table headers, and editable areas. Check text snapshots against the sources, including document-link labels and lists within tables. Record publication-only corrections and accessibility-review limits in the edition manifest and [change log](CHANGELOG.md).

## Prepare a resource edition

Use the [version-number rules](docs/VERSIONING.md#choose-an-edition-number): patches correct publication details without changing meaning, minor versions add compatible guidance, and major versions change the tools or required workflow substantially. Create a complete new edition under `dist/resources/vX.Y.Z/`, with its manifest and text snapshots under `resources/vX.Y.Z/`. Never overwrite, delete, rename, or add files inside an existing edition. Update the public resource index and affected tool-page links to the approved edition. The [resource guide](resources/README.md) describes the preparation steps and links to earlier editions.

## Review and publication

Substantive changes require project-owner review. Pull requests run validation without publishing. Approved changes to `dist/`, versioned resource records, scripts, or the publishing/validation workflows on `main` run the checks before publishing the [primary public hub on GitHub Pages](https://jdbrot.github.io/continuous-Improvement-hub/). Only the prepared `dist/` copy is served on the website; manifests and text snapshots remain on GitHub. General documentation changes do not by themselves publish the site. Confirm that the workflow succeeded, the live pages and downloads open, and the edition has its publication tag and release notes before announcing it.

Google Docs and ChatGPT Sites do not automatically synchronize with GitHub or the primary public hub. The website source remains compatible with the existing ChatGPT Sites edition, which has a separate publishing process. See [Publication and source history](README.md#publication-and-source-history) for details.
