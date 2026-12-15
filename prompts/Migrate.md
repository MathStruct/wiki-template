# Migrate one article

Run these passes separately. Supply the target vault's conventions first. Use the [Functor ledger](../docs/Migration.md) as a worked example of what remains to be done when only part of a page is rewritten.

## 1 · Inventory without edits

```text
Input: [original path and revision, full note, nearby notes, inbound links,
aliases, rendered routes, target conventions, scope of intended change].

Read only. Identify the reader question, the first unexplained step and
the most useful local improvement. Compare with editing the page in place.
For each contiguous source range return a ledger row with original anchor,
meaning, dependencies, proposed destination, action and acceptance test.
Include metadata, citations, proofs, math macros, exercise solutions, diagrams,
code tabs, embeds and block IDs. Mark missing context unknown. Distinguish
actual incoming links from links inferred for testing.

Give one minimal reversible patch plan, a before/after address map, unresolved
risks and a rollback plan. Flag every uncovered source range. Avoid creating
a page whose only purpose is to forward the reader elsewhere.
```

## 2 · Apply a scoped change

```text
Input: [selected ledger rows, original revision, current target files,
local style, compatibility map and evidence].

Verify the baseline still matches. If it changed, reconcile the ledger first.
Implement only the selected rows. Preserve the old entry point, IDs, anchors,
notation and source locations. At an extraction site leave a useful local
answer and a link. Keep deferred material intact. Never silently remove an
exercise, code tab, proof condition or attribution. Add editorial material
as draft. Use a planned stub for a known gap if the target permits it.

Return a focused diff and updated ledger. For each change, show where the
old material ended up. List links, redirects, builds and examples that need
testing. Separate checks actually run from recommendations. Do not publish.
```

## 3 · Independently reconcile

```text
Compare [baseline], [actual diff], [ledger], [old routes and incoming links]
and [rendered output if available]. Account for every original block in both
directions. Check that deferred content stayed intact. Inspect old heading
links, embeds, aliases, proof dependencies, notation, code fences, citations
and exercise answers. Distinguish unverified routes from passing checks.
Return blocking defects with locations, smallest fixes and rollback scope.
Then run the separate two-reader review on the changed material.
```
