# Editing a mathematical wiki

## Choose the question before the template

Write down what a reader should be able to do after one page. “Understand odds” is hard to test. “Given four weights, tell me which two rows to add and why” gives the writer a target.

| Reader's task | Pattern | Test before sharing |
|---|---|---|
| Identify an object | Concept | Can the reader distinguish a near miss? |
| Apply a guarantee | Result | Can they tell whether equality is possible? |
| Perform a calculation | Example | Can they predict what one change will do? |
| Compare code with a definition | Implementation (example) | Are the types compatible and the verification scope explicit? |
| Check a paper | Source | Can they trace the paraphrase to a passage? |
| Choose a route | Map | Can they finish without an unfinished detour? |
| Request an explanation | Planned | Is there one answerable question and a return link? |

Split a note when a reader could seek, cite or revise the new piece independently. Keep the two-line derivation with its claim. In the debate example, the calculation deserves a page because a learner can do it without logarithms. A separate page for each multiplication would interrupt the calculation.

## Write for two entrances

Open concepts with Definition followed by Properties. Open results with Statement and its immediate consequences. Then give Intuition and a worked example. Keep the Intuition shortcut visible for readers who want the concrete case first. Standalone exercises can start with a prediction. A reader arriving at that heading should find the domain, notation, assumptions and quantifiers there. When the notation differs from the original, give both forms once.

Use a wrong turn that produces a measurable difference. Revealing a vertex gives odds 5/4. Conditioning on its value being zero gives 9/4. A reader who computes 9/4 has revealed exactly which distinction needs explaining.

## Note contract

Open **wiki/** in Obsidian. Use a unique filename, even across folders. One YAML block introduces each note.

```yaml
---
id: debate.parity
title: Path parity and monotone revelation
kind: result
status: draft
requires: ["[[Judge odds]]"]
---
```

- **id** is permanent and unique. Use lowercase letters, digits, dots and hyphens. Keep it through renames. A split keeps the original ID at the old entry point and assigns the extracted note a fresh ID.
- **title** matches the filename without .md except for the root index, which has a descriptive site title. Use optional **aliases** for search. Link to the canonical filename, e.g. `[[Judge odds#Definition|the formula]]`. In a table escape the pipe as `\|`.
- **kind** is concept, result, example, source or map. A planned note uses its intended kind. **status** moves from planned to draft to reviewed. Use a nonempty `reviewed_by` list of named reviewers and describe the scope in the note when reviewed. Reopen changed claims as drafts.
- **requires** lists only other notes that must be read first. Leave it empty for self-contained routes. A topic mention, exercise and backlink are ordinary links. These can form cycles. Hard prerequisites must be acyclic.
- Add a short planned stub for a deliberate gap. A visitor should see the question, why it matters and a way back. This keeps accidental typos visible. Never require a planned note.

The checker covers these simple properties, canonical wikilinks and exact headings in ordinary prose. It skips fenced code, inline backtick spans and Templates. Use simple headings. It does not interpret arbitrary Obsidian syntax, HTML, external links or redirects. Adapt the checks to legacy conventions before applying them to another wiki.

## What the published site adds

The site is built with [icosahedrite](https://github.com/MathStruct/Icosahedrite/blob/main/MATHSTRUCT.md). A note can use more than plain Markdown, and still reads as text in Obsidian. Use a form only where a reader gains by it.

- **Fold an answer**: a quote that begins with `[!solution]- Work it out`. `[!hint]` and `[!proof]` fold as well. A `-` closes a proof, which is open otherwise.
- **State a theorem** that others will link to: `> [!theorem] Name`, then the statement, then `^thm-name` on a line of its own. A link to `[[Note#^thm-name]]` is named after it. Lemmas, propositions, definitions and exercises work alike. Keep the note's **Statement** or **Definition** heading, which the checks expect.
- **Ask again later**: `> [!flashcard] Question` with the answer below. The [learning app](https://learning.mathstruct.org) offers a published wiki's flashcards only once the wiki is on its list.
- **Show how notes relate**: `edges:` in the frontmatter, a list of entries such as `{ to: "[[Functor]]", type: requires }`, is shown beside both notes. The field **requires** above is for the checks and is not shown.

**status** is shown below the title and narrows the search. Sections named Definition, Statement, Properties, Intuition, Examples, Implementations or Sources get a shortcut there.

## Lessons from the [Functor trial](Migration.md)

Keep the first draft available for comparison. An analogy needs a precise boundary. A route with the same endpoints can still be a different arrow. Show a changed case with one variable held fixed and one changed. To detect order errors, try a rectangular matrix. To test a converse, try two graphs with equal vertex counts but different loops.

Check rendered anchors, not just filenames. Keep links to related wikis external in a standalone pilot. Restore local links if merging into the source vault. Add repeatable checks for mistakes that survive a read-through.

## Evidence and handoff

Distinguish source statements, editorial examples and derivations in prose. Cite a theorem, section or pinned lines. For software, record version, input, expected result and observed result separately. A declaration lookup, a successful build and an author review answer different questions.

Hand the note to a learner and ask for a changed example. Give a specialist just the heading link and ask for the strongest claim they can justify. Log the first stumble, proposed fix and retest. An AI simulation can prepare these questions. Only record a human review when it happened.
