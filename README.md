# Continuous Improvement Resources

Source code and documentation for the Center for Assessment’s continuous improvement resource hub, supporting the planning, implementation, and evaluation of educational improvement.

The hub helps educators, system leaders, and partners connect four complementary tools: theory of action, logic models, implementation planning, and evaluation planning. Each tool page links to a field guide, template, and checklist. Readers can start with their current question and return to the other tools as their work develops.

## Explore the hub

- [Published resource hub on GitHub Pages](https://jdbrot.github.io/continuous-Improvement-hub/)
- [GitHub source repository](https://github.com/jdbrot/continuous-Improvement-hub)
- [Foundational continuous improvement paper](https://www.nciea.org/wp-content/uploads/2026/10/The_Key_to_Education_Improvements_That_Last_FINAL.pdf)
- [ChatGPT Sites edition](https://ci-resources.jmdbrot.chatgpt.site)
- [Original Google Sites edition](https://sites.google.com/nciea.org/ci-resources/home)
- [Sources and resource inventory](SOURCES.md)
- [How to suggest or contribute changes](CONTRIBUTING.md)

## What this repository makes visible

This repository contains the website’s editable files, included images, and available source history. Its documentation explains how the hub is organized, where linked resources are maintained, and how proposed changes can be reviewed.

The guides, templates, checklists, and companion overview are maintained in 13 linked Google Docs. Their contents and document histories are not included in this initial import. A change to an external document does not appear in this repository unless a corresponding record or snapshot is deliberately added. The foundational paper remains a self-contained publication.

## Project structure

| Location | Contents |
| --- | --- |
| `dist/index.html` | Home page and entry points into the four tools |
| `dist/theory-of-action/` | Theory of action page |
| `dist/logic-models/` | Logic models page |
| `dist/implementation-planning/` | Implementation planning page |
| `dist/evaluation-planning/` | Evaluation planning page |
| `dist/additional-resources/` | Paper, related readings, templates, and community resources |
| `dist/assets/` | Shared styles and included images |
| `preview.mjs` | Local preview server |
| `docs/resource-links.json` | External links recorded in the imported website source |
| `.github/workflows/pages.yml` | Prepares and publishes the website to GitHub Pages |

The website is plain HTML and CSS. The files in `dist/` are the editable website source; no framework build or package installation is required.

## Preview locally

With a current supported Node.js version installed, run this command from the repository root:

```sh
node preview.mjs
```

Open <http://127.0.0.1:4173/>. Stop the server with Ctrl+C. Check affected pages, navigation, keyboard use, and narrow-screen layouts when making website changes.

## Publication and source history

The initial source baseline is commit `3b74d18b4da179f86cabaa3b3d1a1f72eebec33a`, corresponding to the successful publication of ChatGPT Sites version 15 on November 19, 2026. The retrieved history contains 15 source commits dating from November 2 to November 19, 2026. Their original commit messages have been retained.

The primary public hub is hosted on [GitHub Pages](https://jdbrot.github.io/continuous-Improvement-hub/), using source from `main`. The [publishing workflow](.github/workflows/pages.yml) runs automatically when a push or merged pull request changes files in `dist/` or the workflow file itself. Documentation-only changes, including changes to this README, `SOURCES.md`, `CONTRIBUTING.md`, or `docs/`, do not trigger publication. Maintainers can also run the workflow manually for `main` from the repository’s Actions tab. Check the workflow’s result to confirm that an update has been published.

The workflow copies `dist/`, adjusts internal links for the GitHub Pages address, and publishes only that prepared copy. The editable source remains compatible with the existing ChatGPT Sites edition, which has a separate publishing process. Changes made in ChatGPT Sites do not automatically synchronize with this repository or the GitHub Pages hub.

## Attribution and reuse

The published hub attributes the work to the National Center for the Improvement of Educational Assessment and carries a [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) notice. Its existing notice asks those modifying the work to attribute and re-title it. This import preserves that notice and does not introduce a different license. Linked external resources retain their own notices.

The hub also states that the Center for Assessment is responsible for its content and that generative AI helped build the website. Questions about the resources or support applying them can be directed through the [Center’s contact page](https://www.nciea.org/contact/), as linked in the hub.
