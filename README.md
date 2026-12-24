# MathStruct wiki template

[Read the wiki](https://mathstruct.org/wiki-template/) · [Functor](https://mathstruct.org/wiki-template/Functor) · [Critical review and migration ledger](docs/Migration.md) · [Publishing](site/README.md)

A small Obsidian vault for experimenting with how to explain mathematics. Try the same question two ways. Can you reproduce a result by hand? Can you check exactly what the paper claims?

| I want to… | Start here |
|---|---|
| Learn by calculating | [A verdict flips](wiki/Examples/A%20verdict%20flips.md) → [When does a reveal flip the verdict?](wiki/Results/When%20does%20a%20reveal%20flip%20the%20verdict.md) |
| Check a statement | [Judge odds](wiki/Concepts/Judge%20odds.md#definition) · [Path parity](wiki/Results/Path%20parity%20and%20monotone%20revelation.md#statement) · [Paper and Lean correspondence](wiki/Sources/Debate%20reading%20guide.md) |
| Write one new note | [Editorial guide](docs/Guide.md) → [New article prompt](prompts/New.md) → [Review](prompts/Review.md) |
| Adapt an existing wiki | [Functor migration](docs/Migration.md) → [Migration prompts](prompts/Migrate.md) → [Review](prompts/Review.md) |
| Work on a difficult passage | [Six focused prompts](prompts/Techniques.md) |

## Try it in ten minutes

1. Download the [ZIP](https://github.com/MathStruct/wiki-template/archive/refs/heads/main.zip) and unzip it, or clone this repository. Open **wiki/** as a vault in Obsidian. GitHub displays the source but doesn't follow Obsidian wikilinks.
2. Open **Start here**. Try the exercise before expanding the answer. Follow the definition link and check which outcome is in the numerator.
3. Enable the core **Templates** plugin and set its folder to **Templates**. Create a blank note, run **Templates: Insert template**, then choose a [pattern](wiki/Templates). Fill in the ID and replace the writing cues. No community plugins are required.
4. Link it from a route or an existing note. Run the checks below. Ask a reader to try a changed example and a specialist to find the exact claim.

## Reuse in another wiki

Copy the templates, guide and prompts into a working branch. Keep the target's URLs, notation and publishing conventions. Apply the [migration workflow](docs/Migration.md) to one section before changing more. The sample notes are drafts, independent of the source projects. No site build or theme is required. To publish as this wiki does, copy **site/** and the workflow too and set the options in [site.config.ts](site/site.config.ts); **Templates/** is left out of the build. Check rendered routes on your own deployment.

## Check the sample

From the repository root with Python 3.10+ and PyYAML installed (in a virtual environment, run `python -m pip install -r requirements.txt`).

```sh
python check.py
python -m unittest discover -s tests
```

The checker targets this vault's [small Markdown convention](docs/Guide.md#note-contract). Tests include intentional failures and the arithmetic behind the examples. Neither verifies a theorem, a remote reference, or a rendered website.

**Experiment to run first.** Give one reader the [original Functor article](https://github.com/MathStruct/CategoryTheory-ML-Wiki/blob/e964b706a28f383fbccb7cb52cbf549a4298a58c/wiki/Functor.md) and another the [revised article](wiki/Functor.md). Ask both to construct two functors with identical object assignments. Record the first point of confusion and which links they needed. Use that evidence to revise the template.
