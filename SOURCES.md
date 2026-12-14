# Sources and resource inventory

This inventory distinguishes the website’s imported sources, the Google Docs used as working masters, and the resource editions published in this repository. The [public resource index](https://jdbrot.github.io/continuous-Improvement-hub/resources/) provides the current downloads.

## Website source baseline

The imported website baseline is commit `3b74d18b4da179f86cabaa3b3d1a1f72eebec33a`, corresponding to ChatGPT Sites version 15, published November 19, 2026. Its 15 source commits, dating from November 2 to November 19, 2026, retain their original messages.

The initial website inventory, prepared December 12, 2026, records 28 distinct external URLs and their referring pages in [resource-links.json](docs/resource-links.json). It remains a historical inventory of that baseline. The resource manifests record the sources and files for later published editions.

## Published resource edition 1.0.0

Edition **1.0.0** was published on **December 14, 2026**, using the 13 working Google Docs listed below. Their recorded source-modified dates are November 11, 2026; the publication date does not imply that the source content was revised in December.

The edition contains 13 PDFs, 8 editable Word exports for templates and checklists, and 9 text snapshots for the overview, field guides, and checklists. Its [manifest](resources/v1.0.0/manifest.json) records the individual source URLs, source-modified dates, file hashes, and precise publication changes. See [Resource editions](resources/README.md) for the file organization.

Resource wording was preserved. Publication adjustments update five companion-site hyperlinks in the overview and four field-guide PDFs and Markdown snapshots to the GitHub Pages hub. The four checklists’ template links now point to the matching edition 1.0.0 Word files in their PDF, Word, and Markdown copies; visible link labels are unchanged. Word templates are unmodified exports. Word checklists differ only in the hyperlink relationship target, with their document content and layout unchanged.

Page 2 license graphics in the Theory of Action, Implementation Planning, and Evaluation Planning field-guide PDFs were repositioned to correct export overlap or clipping. The Logic Model Field Guide text snapshot restores line breaks between three outcome examples that the Markdown export flattened. These are link and formatting changes; the working Google Docs were not changed for this edition.

## Foundational publication and companion overview

| Resource | Role in the hub | Where maintained |
| --- | --- | --- |
| [The Key to Education Improvements That Last: Continuous Improvement and Evaluation](https://www.nciea.org/wp-content/uploads/2026/10/The_Key_to_Education_Improvements_That_Last_FINAL.pdf) | Foundational paper; a self-contained publication | Center for Assessment website |
| [How the Four Tools Work Together](https://docs.google.com/document/d/1FoBA2fxum_-JCWPFHYbNlZZ3H_iDXuYC6_AgUCd9igY/view) | Companion overview of the tools and their relationships | Google Docs working master; published PDF and text snapshot in edition 1.0.0 |

## Tool resources

The four sets below comprise 12 working Google Docs. Together with the companion overview, they are the 13 source documents for the published resource edition. Links in this table lead to the working masters; use the [resource index](https://jdbrot.github.io/continuous-Improvement-hub/resources/) for the published files.

| Tool | Field guide | Template | Checklist |
| --- | --- | --- | --- |
| Theory of action | [Field guide](https://docs.google.com/document/d/1uFLJ3C35iwYeI2cvWT0h81Egtu4WUel_cnFGTp_UtGc/view) | [Template](https://docs.google.com/document/d/1Mx21ej7yQqvSGlXnbtl37TLFXAT6Xb_qHWlwPJEgosc/view) | [Checklist](https://docs.google.com/document/d/1Y9qQwp-vWV1rhiwA7C1nVGLkwWDhOEY9z8xnkp7A1dI/view) |
| Logic models | [Field guide](https://docs.google.com/document/d/1M04RI7MZVQEbJm_KP3_nxVJQ2N5G_1k-LS2bL3oXYhs/view) | [Template](https://docs.google.com/document/d/133ZqsGkPntfBY6mOkD9D7OIqnWLSGJiDxdsfCGSV3wg/view) | [Checklist](https://docs.google.com/document/d/1R07FmzC2DAom7B7wIh9daU824Q9BaxOFOCoJDrQC2TM/view) |
| Implementation planning | [Field guide](https://docs.google.com/document/d/1jzh_hWDSNZr_HFT4F0ysgDQ16pvinoOCG1HBACIowzM/view) | [Template](https://docs.google.com/document/d/1zvgbwHPe2h5uWwC59GDfVbmsHPBjCkOekohI2iebEKM/view) | [Checklist](https://docs.google.com/document/d/1cBHrL7rJcgs-GV9hlAFN5KNHeTA4K7h-vEu2jb91dRw/view) |
| Evaluation planning | [Field guide](https://docs.google.com/document/d/1FlgzZOfzT-DnmBkTFsMh5n_j_EGrDLYaM0YfWbGgT0A/view) | [Template](https://docs.google.com/document/d/1f1TXz_qMTzeGh8WIqbRKyRAzGeDrqLNOoMtGDno261E/view) | [Checklist](https://docs.google.com/document/d/1kkipibOTNKvnVtsPnXjj-Su-4MQ_iFbTN8FEDdwLTnc/view) |

Google Docs remain the place for working revisions. The versioned repository files record the edition made available to readers. There is no automatic synchronization between them, and Google Docs revision history has not been imported. A future edition should identify its source versions and changes explicitly. Text snapshots support review of wording; PDFs preserve the complete publication layout, and editable Word copies support use of the templates and checklists.

## Related readings and organizations

The Additional Resources page links to three Center for Assessment blogs: [guiding principles](https://www.nciea.org/blog/importance-of-guiding-principles-in-education/) and [a 10-step guide to incorporating program evaluation](https://www.nciea.org/blog/a-10-step-guide-for-incorporating-program-evaluation-in-education-into-the-design-of-educational-interventions/), attributed on the hub to Juan D’Brot, and [connecting evaluation principles to improvement science](https://www.nciea.org/blog/connecting-evaluation-principles-to-improvement-science/), attributed there to Christopher Brandt.

The hub also links to the Comprehensive Center Network, two ERIC-hosted readings, the National Implementation Research Network, WestEd’s Center for School Turnaround and Improvement, and the Carnegie Foundation. Their precise URLs are included in the complete inventory. Linking to these collections does not place their contents or revision histories in this repository.

## Images and editorial responsibility

The imported source includes the Center logo and two bridge graphics in `dist/assets/`. They are preserved from the published hub. The source does not include a separate asset provenance register; this inventory does not invent creator credits or additional reuse permissions.

The existing footer identifies the Center for Assessment as responsible for the hub’s content, records assistance from generative AI in building the site, and provides the existing Creative Commons Attribution 4.0 International notice. The resource exports and text snapshots retain attribution and reuse information. Preserve those statements when revising the website or publishing resource editions.

When adding examples or claims, identify whether the material is illustrative, describes an actual implementation, or reports evaluated results. A planning resource should not be described as evidence of effectiveness unless the supporting evidence establishes that claim. The linked paper remains independent of this website and repository.
