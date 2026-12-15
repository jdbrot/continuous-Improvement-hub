# Current website and earlier editions

Updated December 15, 2026.

The maintained public website is the [Continuous Improvement Hub on GitHub Pages](https://jdbrot.github.io/continuous-Improvement-hub/). Its [published-resource index](https://jdbrot.github.io/continuous-Improvement-hub/resources/) identifies the current resource edition. The [repository](https://github.com/jdbrot/continuous-Improvement-hub) hosts the documentation, site code, resources, and background information.

| Location | Status |
| --- | --- |
| GitHub Pages | Primary maintained website and versioned resource downloads. |
| ChatGPT Sites | Earlier edition retained with a prominent current-site notice and links to the matching GitHub Pages pages. Notice published as Sites version 16 on December 15, 2026. |
| Original Google Sites | Earlier edition remains available. The current-site notice below is prepared; publishing it requires sign-in to the Google Sites editor. It has not yet been applied. |
| Google Docs | Working masters for the resources; they do not automatically replace published downloads. |

## ChatGPT Sites notice

The [earlier ChatGPT Sites edition](https://ci-resources.jmdbrot.chatgpt.site) retains its six original content pages. Each now labels itself as an earlier edition, links to the corresponding current GitHub page and resource index, and declares that current page as its canonical address. The footer identifies ChatGPT Astra 6.3 assistance with website design and development and GitHub's hosting role.

The notice update is source commit `d7872b825626aefecf73a2addbf52a9e6bfedf5f` in the separate Sites source repository. The GitHub repository's original imported website baseline remains `3b74d18b4da179f86cabaa3b3d1a1f72eebec33a`, corresponding to Sites version 15.

## Prepared Google Sites notice

Add an announcement banner to the [original Google Site](https://sites.google.com/nciea.org/ci-resources/home), preferably across all pages:

> This is an earlier edition of the Continuous Improvement Hub. Visit the current hub on GitHub Pages for the maintained website and published resources.

Button label: **Visit the current hub**

Destination: <https://jdbrot.github.io/continuous-Improvement-hub/>

For the original site's footer or introduction:

> The current hub was designed and developed with assistance from ChatGPT Astra 6.3. GitHub hosts the documentation, site code, published resources, and background information, with GitHub Pages serving the website. The Center for Assessment is responsible for the educational content.

Link **current hub** to the GitHub Pages address and **GitHub** to the repository. Publish the Google Sites changes and verify the public page before marking this step complete.

## Release record status

The December 15 update is live on GitHub Pages. The [publication workflow](https://github.com/jdbrot/continuous-Improvement-hub/actions/runs/49590036350) completed its build and deployment jobs successfully. Its separate release-recording job created the [edition 1.0.1 Release](https://github.com/jdbrot/continuous-Improvement-hub/releases/tag/resources-v1.0.1), then stopped when GitHub returned HTTP 403 for the historical 1.0.0 Release request. That release-job failure did not undo the successful website deployment.

| Edition | Tag and Release status | Publication commit |
| --- | --- | --- |
| 1.0.1 | Created and verified. | `dffafd6f65005914340499d6355de6af13361d8c` |
| 1.0.0 | Prepared; creation awaits an authorized account. Published files remain available unchanged. | `dc0f94d2b96756f445a57fd579006e1032183fbe` |

To finish the historical record, create `resources-v1.0.0` at the exact original commit above and publish a non-prerelease GitHub Release using [the prepared notes](../resources/release-notes/v1.0.0.md). Keep edition 1.0.1 marked as the latest Release. Do not substitute the current branch head for the historical target or move an existing edition tag. Verify the resulting tag and Release before updating this status.

## Maintenance

Share the GitHub Pages address for current use. Keep earlier resource-edition downloads available at their versioned addresses. Changes in one hosting service do not synchronize automatically with the others. When an earlier site's notice changes, update this record with the actual publication result.
