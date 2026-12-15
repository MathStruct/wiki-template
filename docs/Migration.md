# Functor · complete migration and simulated review

[Original, all 111 lines](https://github.com/MathStruct/CategoryTheory-ML-Wiki/blob/e964b706a28f383fbccb7cb52cbf549a4298a58c/wiki/Functor.md) · [First pass](https://github.com/MathStruct/wiki-template/blob/1cd7397b65491896329e9d9acb2cef731ffb04df/wiki/Functor.md) · [Revised article](../wiki/Functor.md) · [Prompts](../prompts/Migrate.md)

**Decision.** Keep one definition and its short proofs on Functor. Give three independent tasks their own addresses. A learner can [count extensions](../wiki/Examples/Two%20functors%20with%20the%20same%20object%20map.md), a reader looking for applications can [compare constructions](../wiki/Examples/Functor%20examples%20by%20construction.md), and a programmer can [inspect implementations](../wiki/Examples/Functors%20in%20code.md). Keeping all the code inline made it hard to find the sources. Splitting each law into its own note would have made it hard to check a single definition.

## Pass 1 · Inventory

I used the original vault at e964b70, including the exercise pages and Julia dependencies. Searching its Markdown for direct Functor wikilinks found 62 occurrences in 54 files, including plural labels. No direct Functor heading links appeared in that search. Preserve Examples and Properties anyway for external readers. There were no source aliases or explicit block IDs. The source has a TikZ figure, five tags, one tab group, two Julia excerpts, one Lean excerpt and one Haskell excerpt.

The published entry is [Functor](https://mathstruct.org/CategoryTheory-ML-Wiki/Functor). This experiment keeps the same relative path under [wiki-template](https://mathstruct.org/wiki-template/Functor). The earlier sandbox path `Concepts/Functor` had never been deployed. The original site and its backlinks are unchanged. Keep the two sites separate until human review.

## Pass 2 · Coverage and decisions

| Lines | Destination and action | Check |
|---|---|---|
| 1–12 | Functor frontmatter and Definition. Retain all tags and both notation conventions | Read composition in both orders of notation |
| 13–16 | Sources. Move quotations and bibliographic locators after the article | Named sources and enriched variant remain reachable |
| 17–26 | Definition. Keep TikZ source and add a text explanation | Horizontal assignments versus vertical arrows, light and dark SVG |
| 27–29 | Examples and parallel-arrow exercise. Derive six chain maps and vary arrow direction | Two, one and zero choices with fixed images |
| 30–31 | Examples. Explain the square obstruction, preorder uniqueness and monoid laws | Fixed endpoints alone cannot force equality of paths |
| 32 | Examples and Julia. Expand the matrix proof with a rectangular input | Multiply a 3×2 matrix by a 2×2 matrix |
| 33 | Gallery, Interpret a schema. Keep graph, net and port cases. Type both Hom constructions | Precompose in the contravariant case |
| 34–36 | Gallery. Group constructions by operation, preserve links and programming examples | Direct and inverse images have opposite directions |
| 37–38 | Properties and gallery. Prove isomorphism preservation and bound the conductor analogy. Retain the list calculation, graph examples and topology | Equal counts fail to detect a loop |
| 39–42 | Properties. Keep collapsed models, natural transformations and composition proof | Exercise 3.43 asks for category laws as well |
| 43–47 | Properties. Qualify size, choice, strength and preservation claims | Separate extra structure from automatic properties |
| 48–79 | Code, Julia. Retain dependencies, documentation, both sessions and expected results | Teaching-library type mismatch disclosed |
| 80–89 | Code, Lean. Add imports and bind the formerly free C | Distinguish declaration checks from proofs |
| 90–111 | Code, Haskell. Hide Prelude's class and retain instances and closing fence | Predict the result of nested mapping |

No range is deferred. This records coverage and editorial changes. The excerpts remain drafts. No claim of mathematical certification follows from covering every line.

## Pass 3 · Critical review of the first pass

These are simulated readings by the editor. No independent learner, specialist or original author has signed off.

### Beginner · assume functions and basic arithmetic

**Blocking issue.** “It also has to agree with itself when a trip is split into legs” offered no way to decide when two trips were equal. Two trains reaching the same station can be different routes. The reader had to follow the example, then infer what an identity does. The first pass also jumped from a preorder to a dense catalogue without a worked calculation.

**Revision and retest.** The Intuition section answers the station question locally after the definition and properties. Staying put supplies identities. A source equality forces one choice of composite. Dropping that equality permits a separate direct route. Reversing one of two lines leaves one candidate. Reversing both leaves none. The intuitive explanation is self-contained. A learner can stop after the exercise. The gallery assumes more background, particularly the schema and topology sections.

**Remaining risk.** A train metaphor can suggest that endpoints determine paths. Ask a reader to draw two routes with the same endpoints and explain which equality the example actually assumes. If they cannot, revise the example before adding more applications.

### Specialist · arrive at Definition

**Blocking issues.** The first pass grouped both Hom expressions under covariant set-valued functors. For `f : x → y`, precomposition sends `Hom(y,b)` to `Hom(x,b)`. The domain is the opposite category. The phrase “counting vertices … are functors” conflated extraction of a set with its cardinality. One isolated vertex and one looped vertex refute the converse. An unrestricted claim about Haskell strength also needed a lawful model.

**Revision and retest.** The definition fixes variance, types, units and order. The gallery gives domains and arrow actions. Properties proves the invariant in the correct direction. The rectangular matrix product rules out accidentally composing in reverse. The code page flags that the teaching library's declared arrow types differ from those of the illustrative map. A rendered tab does not establish that the code typechecks.

**Remaining risk.** External source locators are inherited. Julia, GHC and Lean were not run. Ask the original author whether the teaching example should use a separate category of finite ordinals with integer-vector maps before treating it as executable.

## Reconciliation and rollback

All 38 distinct links back to the CT wiki matched its sitemap during migration. The two exercise anchors were checked against rendered HTML. The correct fragments are `exercise-340` and `exercise-343`. Source heading punctuation alone would have produced broken links. CI checks the local rendered pages, figure, tabs, key fragments and exercise link strings. It does not continuously fetch the other website.

For a real port, keep the target's existing paths, query conventions, local links and source code until the replacements have passed the target build. Compare the parent and extracted notes against this ledger. Revert the migration and its accompanying links together if an address or claim is lost. No change to the original repository is needed to undo this experiment.
