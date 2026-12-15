# Current website and earlier editions

Updated December 15, 2026.

The maintained public website is the [Continuous Improvement Hub on GitHub Pages](https://jdbrot.github.io/continuous-Improvement-hub/). Its [published-resource index](https://jdbrot.github.io/continuous-Improvement-hub/resources/) identifies the current resource edition. The [repository](https://github.com/jdbrot/continuous-Improvement-hub) hosts the documentation, site code, resources, and background information.

| Location | Status |
| --- | --- |
| GitHub Pages | Primary maintained website and versioned resource downloads. |
| ChatGPT Sites | Earlier edition retained with a prominent current-site notice and links to the matching GitHub Pages pages. Notice published as Sites version 16 on December 15, 2026. |
| Original Google Sites | Earlier edition retained with an all-pages current-hub banner and an AI/GitHub footer disclosure. Published and verified across all seven pages on December 15, 2026. |
| Google Docs | Working masters for the resources; they do not automatically replace published downloads. |

## ChatGPT Sites notice

The [earlier ChatGPT Sites edition](https://ci-resources.jmdbrot.chatgpt.site) retains its six original content pages. Each now labels itself as an earlier edition, links to the corresponding current GitHub page and resource index, and declares that current page as its canonical address. The footer identifies ChatGPT Astra 6.3 assistance with website design and development and GitHub's hosting role.

The notice update is source commit `d7872b825626aefecf73a2addbf52a9e6bfedf5f` in the separate Sites source repository. The GitHub repository's original imported website baseline remains `3b74d18b4da179f86cabaa3b3d1a1f72eebec33a`, corresponding to Sites version 15.

## Google Sites notice

The [original Google Site](https://sites.google.com/nciea.org/ci-resources/home) remains available as an earlier edition. Its all-pages announcement banner reads:

> This is an earlier edition of the Continuous Improvement Hub. Visit the current hub on GitHub Pages for the maintained website and published resources.

Button label: **Current hub**

Destination: <https://jdbrot.github.io/continuous-Improvement-hub/>

The shared footer retains the existing attribution, license notice, contact link, and suggested citation, and adds:

> The current hub was designed and developed with assistance from ChatGPT Astra 6.3. GitHub hosts the documentation, site code, published resources, and background information, with GitHub Pages serving the website. The Center for Assessment is responsible for the educational content.

The footer links **current hub** to the GitHub Pages address and **GitHub** to the repository. The banner and footer were published on December 15, 2026. The published view was checked on all seven pages: Home, Explore the Tools, Additional Resources, Theory of Action, Logic Models, Implementation Planning, and Evaluation Planning. Each displays the notice and ChatGPT Astra 6.3 disclosure with the intended hub and repository links.

## Release record status

Both published resource editions have verified tags and stable GitHub Releases. Edition 1.0.1 remains the latest Release.

The [original publication workflow](https://github.com/jdbrot/continuous-Improvement-hub/actions/runs/49590036350) successfully built and deployed the December 15 website update and created the edition 1.0.1 Release. Its release-recording job then stopped when GitHub returned HTTP 403 for the historical 1.0.0 Release request. The historical record was subsequently created and verified through the signed-in repository owner's session at the original publication commit. The earlier workflow retains its historical failure result; that failure did not undo the successful website deployment.

| Edition | Tag and Release status | Publication commit |
| --- | --- | --- |
| 1.0.1 | [Created and verified; latest Release](https://github.com/jdbrot/continuous-Improvement-hub/releases/tag/resources-v1.0.1). | `dffafd6f65005914340499d6355de6af13361d8c` |
| 1.0.0 | [Created and verified](https://github.com/jdbrot/continuous-Improvement-hub/releases/tag/resources-v1.0.0). Original published files remain unchanged. | `dc0f94d2b96756f445a57fd579006e1032183fbe` |

The release registry pins both editions to these publication commits. The [follow-up publication workflow](https://github.com/jdbrot/continuous-Improvement-hub/actions/runs/49606052567) completed all three jobs successfully: validation/build, GitHub Pages deployment, and release verification. Both existing edition tags and Releases were preserved. Future website changes preserve these publication records.

## Maintenance

Share the GitHub Pages address for current use. Keep earlier resource-edition downloads available at their versioned addresses. Changes in one hosting service do not synchronize automatically with the others. When an earlier site's notice changes, update this record with the actual publication result.
