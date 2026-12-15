# Versions and publication

The repository keeps two related records: Git commits record changes to the whole project, while resource editions identify the collection that readers download. ChatGPT Sites version 15 identifies the imported website baseline; it is not a resource edition number.

## Choose an edition number

Use `MAJOR.MINOR.PATCH` for the resource collection. The number applies to a complete edition, including unchanged resources carried forward.

| Change | Number | Examples |
| --- | --- | --- |
| Correct presentation or publication details without changing the tools' meaning or intended use | Patch: `1.0.0` → `1.0.1` | Repair a link, improve document title or table-header structure, correct an export layout, or clarify attribution/disclosure |
| Add compatible guidance or resources | Minor: `1.0.1` → `1.1.0` | Add an optional example, extend a field guide, or add a resource that readers can use alongside existing plans |
| Change the tools' meaning, required workflow, or template structure enough that existing users need to reconsider their work | Major: `1.1.0` → `2.0.0` | Replace a core approach, substantially redesign a template, or retire a resource from the current collection |

Edition **1.0.1**, dated **December 15, 2026**, is a patch to the publication: it improves Word titles and table-header structure and updates edition links without changing the continuous improvement guidance. Edition **1.0.0** remains available. The [change log](../CHANGELOG.md) records the actual changes; edition dates identify publication, not a new date of authorship.

Routine website navigation, styling, or repository-documentation changes need a descriptive Git commit. They need a new resource edition only when published resource files or edition records change. Explain the chosen increment in the proposed change and obtain project-owner review for substantive revisions.

## Preserve published editions

Never overwrite, delete, rename, or add files inside an already published edition. Corrections belong in a new directory under both `dist/resources/vX.Y.Z/` and `resources/vX.Y.Z/`. Keep earlier downloads, manifests, and text snapshots available so an earlier citation still identifies the same material.

Each edition's manifest records its source documents, dates, file paths, sizes, hashes, and publication adjustments. A `resources-vX.Y.Z` Git tag and a GitHub Release identify the publication commit and describe the edition. Existing edition tags must not move. The resource-edition number does not replace the full Git history.

The approved release registry is `resources/releases.json`; narrative notes live under `resources/release-notes/`. After Pages deployment succeeds, the recording job creates missing approved Releases using job-scoped `contents: write` access. It verifies that existing edition tags identify unchanged files and leaves existing stable Releases intact. The initial 1.0.0 record is pinned to its original December 14 commit. Only the current edition may temporarily use the `current` bootstrap target. Retain the first successfully deployed SHA; if recording fails before a tag exists, retry that publication or pin its SHA in the registry instead of attaching the edition to a later website change.

Historical commits with different workflow files may require permissions beyond the Actions token. If GitHub refuses such a historical Release, preserve its intended commit and complete the authorized Release through the repository owner; never change the tag target to avoid the restriction.

The Google Docs remain the working masters. Prepare an approved edition deliberately; editing a working Doc does not update its published PDF, Word copy, or text snapshot. Editing a snapshot also does not update the working Doc. ChatGPT Sites and GitHub Pages have separate publishing processes and no automatic synchronization.

## Automated publication checks

Run this from the repository root before submitting uncommitted changes:

```sh
python3 scripts/validate_hub.py --base-ref HEAD
```

For changes already committed on a branch, use the commit before that work, such as the pull request's base commit, in place of `HEAD`.

The validator checks every edition's file membership, paths, sizes, hashes, and counts; checks internal HTML links, assets, and anchors; and checks basic page language, title, H1, main landmark, skip link, link/button names, and image alt attributes. It also prepares a temporary Pages copy and verifies that its internal URLs remain within the project address.

Existing edition bytes are compared with the Git base before the change, the original edition 1.0.0 publication commit, and any available resource-edition tags. Full history and tags must be available. New edition directories are allowed; changes inside existing ones fail.

Pull requests run validation without deployment or write permissions. Publication from `main` runs the same checks before uploading the prepared `dist/` copy. Changes to the site, edition files/records, scripts, or publishing/validation workflows trigger that publication check. General README, contribution-guide, and version-guide edits do not by themselves publish the site.

## Manual review remains a gate

Before approving publication, check keyboard navigation and visible focus, skip-link behavior, headings and reading order, text and non-text contrast, zoom and narrow-screen layouts, useful link names, and meaningful alternatives for images. Use assistive technology to check the changed pages and documents where possible. Review PDF reading order, tags and tables, and Word headings, table headers, and editable areas. Record what was checked and any remaining limitations in the pull request or release notes.

The automated checks do not measure contrast or visual layout, run a screen reader, inspect PDF/Word accessibility, assess alternative-text quality, or establish WCAG conformance. They do not fetch external URLs. Complete those checks manually, then confirm the successful workflow and the live pages/downloads before announcing an edition.
