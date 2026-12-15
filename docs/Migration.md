# Rehearsal · Functor

**Goal** — Can a reader exhibit two functors that agree on objects? This is a partial prototype of a rewrite. The original remains authoritative. Nothing here replaces the old page.

[Original at e964b70](https://github.com/MathStruct/CategoryTheory-ML-Wiki/blob/e964b706a28f383fbccb7cb52cbf549a4298a58c/wiki/Functor.md) · [Concept prototype](../wiki/Concepts/Functor.md) · [Example prototype](../wiki/Examples/Two%20functors%20with%20the%20same%20object%20map.md)

## Before changing anything

Inventory incoming links from the full vault, embeds, explicit block IDs, alias uses, heading fragments and published URLs. In a checkout, start with `git grep -in functor -- '*.md'`, then inspect generated routes and backlinks. Commit a baseline including uncommitted author work only with its owner's agreement. Use a branch for one coherent change.

## Coverage ledger

| Original lines | Material | Prototype decision | Required in a live migration |
|---|---|---|---|
| 1–12 | Tags, object and arrow assignments, laws | Rewrite in Definition | Keep old tags if queried and both composition conventions |
| 13–16 | Quotations and book references | Deferred | Keep attribution and exact locators |
| 17–26 | TikZ diagram | Deferred | Preserve source and verify rendered arrows |
| 27–29 | Examples, chains, parallel arrows | Extract parallel arrows | Keep Examples heading, chain count and exercise link |
| 30–31 | Presented categories, preorders, monoids | Explain preorder case | Retain equation constraint and monoid case |
| 32–38 | Matrices, instances, standard functors, programming, analogy | Deferred | Keep examples and links. Verify matrix indexing against Julia |
| 39–47 | Properties and proof links | Deferred | Retain Properties anchor and all claims |
| 48–79 | Tabs and two Julia examples | Deferred | Preserve dependencies and separate fresh-session example |
| 80–89 | Lean declarations | Deferred | Check against the target Mathlib version |
| 90–111 | Haskell and closing tab fence | Deferred | Preserve examples and syntax. Record build status |

“Deferred” means **leave in place**. Copying this prototype over the original would lose material. In the target, start by adding the motivating paragraph and extracting just the parallel-arrow example. Keep the rest of the source intact.

## Compatibility rehearsal

| Existing address | Expected after the first patch |
|---|---|
| `[[Functor]]` | Same file and title, new motivating question |
| `[[Functor#Examples]]` | Same heading, short answer and a link to the extracted example |
| `[[Functor#Properties]]` | Same heading and content |
| Seven Sketches exercise link in line 29 | Still reachable from Examples |

These are compatibility targets, not a census of incoming links. This sandbox does not contain the full legacy vault. Published routes, backlinks, embeds, code execution and Quartz rendering remain unverified.

## Review and undo

Ask a learner to reverse the two destination arrows. There should now be no functor with the fixed assignment. Ask a specialist to translate the composition law between the two conventions. Diff the ledger against the branch, inspect actual inbound links and render both old anchors. A missing target or unaccounted block blocks replacement. Keep the change isolated so a revert restores the old entry and removes the extracted link together.
