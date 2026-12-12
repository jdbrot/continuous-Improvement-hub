# Contributing to Continuous Improvement Resources

Feedback from educators, researchers, and partners can help improve the hub’s clarity, accuracy, accessibility, and usefulness.

## Suggest a change

If GitHub Issues is enabled, open an issue identifying the affected page, the concern, and your suggested improvement. Include a supporting source when proposing a factual or substantive change. If the repository accepts pull requests, you may submit a focused revision with a short explanation. Otherwise, use the contact link in the live site’s footer.

## Preserve the content’s purpose

Keep these distinctions clear:

- A **theory of action** explains the strategy, expected changes, and reasoning connecting them.
- A **logic model** maps resources, activities, outputs, and outcomes.
- An **implementation plan** assigns work, responsibilities, resources, timing, and monitoring routines.
- **Evaluation planning** connects meaningful questions with evidence and its use in learning and decisions.

Use plain language and “partners.” Identify assumptions and support evaluative claims. Label invented examples as illustrative, identify adaptations, and describe actual implementations and their evidence accurately. A plausible example does not establish effectiveness.

The hub links to documents maintained outside this repository. Identify when a proposal also requires an update to a linked resource; editing an HTML page does not update that document. Preserve the paper’s ability to stand on its own.

Retain existing attribution, licensing notices, and the disclosure of generative AI assistance. Flag proposed changes to those statements for review.

## Check your revision

The current site uses static HTML and CSS in `dist/`. From the repository root, run `node preview.mjs` and open <http://127.0.0.1:4173/>. No dependency installation or build is required for the current source.

Check affected links, navigation, headings, keyboard access, readable contrast, descriptive link text, and layout on narrow screens. Describe what you checked and any limitations in your proposal.

## Review and publication

Substantive changes require project-owner review. Repository changes and publication are separate steps: a merged pull request does not itself confirm an update to the live hub. Publication follows the project’s documented Sites workflow.
