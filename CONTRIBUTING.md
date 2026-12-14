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

The current site uses static HTML and CSS in `dist/`. From the repository root, run `node preview.mjs` and open <http://127.0.0.1:4173/>. No dependency installation or build is required for the current source.

Check affected links, navigation, headings, keyboard access, readable contrast, descriptive link text, and layout on narrow screens. Describe what you checked and any limitations in your proposal.

For resource editions, compare the exported wording, tables, links, and figures with the approved working documents. Open the PDFs and editable Word files to check that content and license notices are readable and complete. Check text snapshots against the sources, including document-link labels and lists within tables. Record publication-only corrections in the edition manifest and [change log](CHANGELOG.md).

## Prepare a resource edition

Use a new versioned directory for a new published edition and keep earlier editions available. Place public PDFs and editable Word files under `dist/resources/vX.Y.Z/`, with the manifest and text snapshots under `resources/vX.Y.Z/`. Update the public resource index and affected tool-page links to the approved edition. The [resource guide](resources/README.md) describes the export and publication steps.

## Review and publication

Substantive changes require project-owner review. Merging approved changes to `dist/` or `.github/workflows/pages.yml` into `main` starts the publishing workflow for the [primary public hub on GitHub Pages](https://jdbrot.github.io/continuous-Improvement-hub/). Changes only to documentation, manifests, or text snapshots outside `dist/` do not trigger publication. Confirm that the workflow succeeded and the live pages and downloads open before treating an edition as published.

Google Docs and ChatGPT Sites do not automatically synchronize with GitHub or the primary public hub. The website source remains compatible with the existing ChatGPT Sites edition, which has a separate publishing process. See [Publication and source history](README.md#publication-and-source-history) for details.
