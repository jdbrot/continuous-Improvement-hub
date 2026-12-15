# Accessibility review notes

Status recorded December 15, 2026. These notes describe a focused review and its limits; they are not a WCAG conformance claim.

## Website structure and baseline checks

The website uses English language metadata, descriptive page titles, one main heading per page, structured section headings, named navigation regions, and a skip link to the main content. Links have descriptive accessible names, and the resource downloads identify their formats. Logos have alternative text; the decorative bridge illustration is omitted from the accessibility tree with an empty alt attribute.

The shared CSS provides visible keyboard focus, responsive layouts, and reduced-motion support. Static review checks the markup and declared styles; it does not establish how every browser or assistive technology presents them.

Focused live checks of the homepage and Published Resources page confirmed that the skip link appeared on the first Tab press, Enter moved focus to the main content, and the next Tab proceeded to a content link. Selected in-page navigation and visible focus were also checked. Sampled text styles on those pages did not identify a contrast issue against their solid backgrounds. These results cover the tested pages and interactions, not a complete site audit.

## December 15 verification of the updated website

The eight updated HTML pages were rendered in Chrome in a local preview using individual 320 CSS-pixel-wide frames. Each frame reported a 320-pixel viewport and 305-pixel content width after its scrollbar; document scroll width also measured 305 pixels on every page, with no page-level horizontal overflow. All included images loaded. Screenshots of representative page openings showed the navigation wrapping and the main layouts stacking without clipping. This checks narrow-layout behavior in that browser, not every device, orientation, or browser zoom setting.

The new About page was also checked at a desktop viewport. The first Tab reached the skip link, Enter focused the main landmark, the next Tab reached the Home breadcrumb, and the three section links were reachable in order. Activating the Accessibility section link and pressing Tab reached the accessibility-notes link. Keyboard focus had a visible 3-pixel outline. The desktop document had no horizontal overflow. The page and all seven other footers included the expanded AI and hosting disclosure.

The earlier ChatGPT Sites edition's current-site notice was inspected in a browser preview before publication. Its current-page link was keyboard reachable with visible focus, and the homepage notice was readable without obscuring the existing content.

## Downloaded resources

PDF and Word accessibility require separate review. Edition 1.0.1 designates the header rows in 18 reviewed multicolumn Word data tables and adds descriptive core-title metadata to all eight Word files. The 12 single-column entry areas retain their existing structure. The four checklist links now reference the matching edition's Word templates.

All eight final Word files opened and rendered successfully through the document renderer. Every one of their 16 pages was visually reviewed. Page counts, extracted text, and comparison-render pixels at 110 dpi matched the previous edition; existing styles, images, and alternative text were preserved. All 13 PDFs, covering 30 pages, retained their previous text and appearance. Nine PDFs remain byte-identical; four contain updated checklist link annotations.

The PDFs retain their existing tags, language information, titles, headings, and figure alternatives. These structural and visual checks do not establish the reading order, table navigation, or usability of every document with assistive technology. They were not performed in Microsoft Word desktop or a screen reader. See the [resource version guide](../resources/README.md) and [edition manifest](../resources/v1.0.1/manifest.json) for the exact changes and preservation checks.

## Further manual checks

- Complete keyboard and assistive-technology journeys across the current website, including the About page and document downloads.
- Screen-reader use, including headings, navigation, link lists, tables, and the theory-of-action diagram in the resources.
- Additional device/orientation layouts, 200–400% browser zoom, text enlargement, and user text-spacing settings beyond the completed 320-pixel frame check.
- Target sizes and spacing in rendered layouts, with applicable inline-link and spacing exceptions considered.
- Document reading order, header associations, and editable-template use in the applications readers rely on.

These checks have not been reported as completed. The review record should be updated with the pages or files, browser or application, method, and outcome when they are performed.

## Report a barrier

Use the [Center for Assessment contact page](https://www.nciea.org/contact/) or a [GitHub issue](https://github.com/jdbrot/continuous-Improvement-hub/issues). Identify the page or resource, describe what prevented you from using it, and include the browser or assistive technology if helpful.
