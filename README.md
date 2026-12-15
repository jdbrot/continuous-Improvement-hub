# Continuous Improvement Resources

Website source, published resources, and documentation for the Center for Assessment’s continuous improvement resource hub, supporting the planning, implementation, and evaluation of educational improvement.

The hub helps educators, system leaders, and partners connect four complementary tools: theory of action, logic models, implementation planning, and evaluation planning. Each tool page offers a field guide, template, and checklist. Readers can start with their current question and return to the other tools as their work develops.

## Explore the hub

- [Published resource hub on GitHub Pages](https://jdbrot.github.io/continuous-Improvement-hub/)
- [Published resources and downloads](https://jdbrot.github.io/continuous-Improvement-hub/resources/)
- [About this site and its development](https://jdbrot.github.io/continuous-Improvement-hub/about/)
- [GitHub source repository](https://github.com/jdbrot/continuous-Improvement-hub)
- [Foundational continuous improvement paper](https://www.nciea.org/wp-content/uploads/2026/10/The_Key_to_Education_Improvements_That_Last_FINAL.pdf)
- [ChatGPT Sites edition](https://ci-resources.jmdbrot.chatgpt.site)
- [Original Google Sites edition](https://sites.google.com/nciea.org/ci-resources/home)
- [Sources and resource inventory](SOURCES.md)
- [Edition history](CHANGELOG.md)
- [How to suggest or contribute changes](CONTRIBUTING.md)
- [Resource versioning policy](docs/VERSIONING.md)
- [Accessibility checks and remaining work](docs/ACCESSIBILITY.md)
- [AI assistance and hosting](docs/AI_USE.md)

## What this repository makes visible

This repository contains the website’s editable files, included images, and available source history, together with versioned editions of the companion resources. The current edition, **1.0.1**, published on **December 15, 2026**, contains 13 PDFs, 8 editable Word documents for the templates and checklists, and 9 Markdown text snapshots for the overview, field guides, and checklists. It improves Word table-header structure and document-title metadata and updates checklist links to the matching edition. Resource wording is preserved. The original **1.0.0** edition, published on December 14, remains available unchanged.

The 13 Google Docs remain the working masters. GitHub records what was published in each edition; changes in Google Docs appear here only when a new edition is deliberately prepared. The [current edition manifest](resources/v1.0.1/manifest.json) records source URLs, source-modified dates, file hashes, the prior edition, and publication adjustments. Edition 1.0.1 was prepared from the published 1.0.0 files without revising the Google Docs. Google Docs revision history has not been imported. The foundational paper remains a separate, self-contained publication.

The release policy pairs each published resource edition with a named tag, `resources-vX.Y.Z`, and a GitHub Release. [Edition 1.0.0](https://github.com/jdbrot/continuous-Improvement-hub/releases/tag/resources-v1.0.0) and [edition 1.0.1](https://github.com/jdbrot/continuous-Improvement-hub/releases/tag/resources-v1.0.1) have verified tags and Releases at their original publication commits. Edition 1.0.1 remains the latest Release. The [release registry](resources/releases.json) pins both publication commits, and the [publication status](docs/MIGRATION.md#release-record-status) records completion of the historical Release. Website-only changes remain visible in Git history without requiring a new resource edition.

See [Resource editions](resources/README.md) for the files included and the process for preparing future editions.

## Project structure

| Location | Contents |
| --- | --- |
| `dist/index.html` | Home page and entry points into the four tools |
| `dist/theory-of-action/` | Theory of action page |
| `dist/logic-models/` | Logic models page |
| `dist/implementation-planning/` | Implementation planning page |
| `dist/evaluation-planning/` | Evaluation planning page |
| `dist/additional-resources/` | Paper, related readings, templates, and community resources |
| `dist/resources/index.html` | Public resource index |
| `dist/about/index.html` | Public development, hosting, and accessibility information |
| `dist/resources/v1.0.1/` | Current PDF and editable Word downloads |
| `dist/resources/v1.0.0/` | Preserved first-edition downloads |
| `dist/assets/` | Shared styles and included images |
| `resources/vX.Y.Z/text/` | Readable text snapshots for reviewing each edition's wording and changes |
| `resources/vX.Y.Z/manifest.json` | Sources, dates, hashes, and publication adjustments for each edition |
| `resources/releases.json` | Approved release records and original publication commits |
| `docs/` | Background records, AI assistance, versioning, migration, and accessibility notes |
| `scripts/` | Publication validation, Word-header repair, and release recording |
| `preview.mjs` | Local preview server |
| `docs/resource-links.json` | Historical link inventory from the imported website source |
| `.github/workflows/pages.yml` | Prepares and publishes the website to GitHub Pages |

The website uses plain HTML and CSS in `dist/`; no framework build or package installation is required. Published resource downloads also live under `dist/`.

## Preview locally

With a current supported Node.js version installed, run this command from the repository root:

```sh
node preview.mjs
```

Open <http://127.0.0.1:4173/>. Stop the server with Ctrl+C. Check affected pages, navigation, keyboard use, and narrow-screen layouts when making website changes.

## Publication and source history

The initial source baseline is commit `3b74d18b4da179f86cabaa3b3d1a1f72eebec33a`, corresponding to the successful publication of ChatGPT Sites version 15 on November 19, 2026. The retrieved history contains 15 source commits dating from November 2 to November 19, 2026. Their original commit messages have been retained.

The primary public hub is hosted on [GitHub Pages](https://jdbrot.github.io/continuous-Improvement-hub/), using source from `main`. The [publishing workflow](.github/workflows/pages.yml) validates relevant changes before preparing and deploying the site. Its triggers include public files in `dist/`, versioned edition records, release records, maintenance scripts, and publishing/validation workflow files. General README and background-document edits do not by themselves republish the website. Maintainers can also run the workflow manually for `main` from the repository’s Actions tab. Pull requests have a separate validation workflow and do not deploy the public site.

The checks verify internal links, local assets and anchors, basic HTML accessibility structure, manifest counts and file fingerprints, and preservation of earlier editions. After successful deployment, a separate job records missing approved Releases using job-scoped write access; it verifies existing edition tags and never moves them. Check the workflow result, the live pages and downloads, and the Release record before treating publication as complete. Automated checks do not replace the manual accessibility review described in [Accessibility](docs/ACCESSIBILITY.md).

The workflow copies `dist/`, adjusts internal links for the GitHub Pages address, and publishes only that prepared copy. The earlier ChatGPT Sites and Google Sites editions have separate publishing processes and display notices directing readers to the maintained GitHub hub. Google Docs, Google Sites, and ChatGPT Sites do not automatically synchronize with this repository or the GitHub Pages hub. The [migration record](docs/MIGRATION.md) identifies the current destination and the state of the earlier sites.

## Attribution and reuse

The published hub attributes the work to the National Center for the Improvement of Educational Assessment and carries a [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) notice. Its existing notice asks those modifying the work to attribute and re-title it. The published resources retain their attribution and license notices. Linked external resources retain their own notices.

The website was designed and developed with assistance from **ChatGPT Astra 6.3**. **GitHub hosts the documentation, site code, published resources, and background information; GitHub Pages serves the public website.** The Center for Assessment is responsible for the educational content and the decisions about its use. The [AI assistance record](docs/AI_USE.md) explains the development role and the distinction between website development and the authorship of the educational resources.

Questions about the resources or support applying them can be directed through the [Center’s contact page](https://www.nciea.org/contact/), as linked in the hub.
