---
id: ct.functor
requires: []
title: "Functor"
kind: concept
status: draft
tags: [definition, example, theorem, proof, program]
---

**If I tell you where every station goes on a new map, have I told you where every journey goes?** Suppose the old map has one line from A to B. The new one has two lines from X to Y, local and express. Even after choosing A ↦ X and B ↦ Y, you still have to pick a line.

So there are **two choices**. A **functor** translates both stations and journeys. It has to give the same answer whether you translate a trip all at once or one leg at a time.

[[Functor#Definition|Formal definition]] · [[Functor#Examples|Examples]] · [[Functor#Properties|Properties]] · [[Functors in code|Code]]

## What can go wrong?

In a category, stations play the role of **objects**. Journeys play the role of **arrows**. Each station has an identity journey, staying put. Composing journeys means following one by the next. Joining three legs in either grouping gives the same journey.

Imagine a third station C. Your source treats the direct trip A → C as equal to going via B. If you choose the local line for A → B and the shuttle for B → C, what must you choose for A → C?

**The local line followed by the shuttle.** Choosing a different express route with the same endpoints would break the source equality. The equality is an assumption about this map. In a map recording every route separately, a direct train and a two-leg journey could be distinct.

Try [[Two functors with the same object map|changing just the available lines]].

## Definition

For [categories](https://mathstruct.org/CategoryTheory-ML-Wiki/Category) $C,D$, a **covariant functor** $F:C\to D$ assigns each object $x$ of $C$ an object $Fx$ of $D$ and each arrow $f:x\to y$ an arrow $Ff:Fx\to Fy$. For each $x$ and every composable pair $f:x\to y$, $g:y\to z$ it satisfies
$$
F(1_x)=1_{Fx},\qquad F(g\circ f)=Fg\circ Ff.
$$
Here $1_x$ is the identity on $x$. Both $g\circ f$ and $f\mathbin{;}g$ mean **first $f$, then $g$**. In the source wiki's notation the second law is $F(f\mathbin{;}g)=Ff\mathbin{;}Fg$.

```tikz
\usepackage{tikz-cd}
\begin{document}
\begin{tikzcd}
a \arrow[d, "f"'] \arrow[r, maps to] & F(a) \arrow[d, "F(f)"] \\
b \arrow[r, maps to] & F(b)
\end{tikzcd}
\end{document}
```

The vertical arrows are journeys. The horizontal symbols show assignments between categories. They are not additional arrows of either category.

## Examples

**When are stations enough?** In a [preorder](https://mathstruct.org/CategoryTheory-ML-Wiki/Preorder) there is one arrow $x\to y$ if $x\le y$ and none otherwise. Hence an object assignment extends exactly when it is a [monotone map](https://mathstruct.org/CategoryTheory-ML-Wiki/Monotone-Map), and then uniquely. From the two-element chain to the three-element chain the possible image pairs are $00,01,02,11,12,22$. Parallel arrows destroy uniqueness, as in [Exercise 3.40](https://mathstruct.org/CategoryTheory-ML-Wiki/Exercises/7S-Chapter-3-Exercises#exercise-340).

**When do equations matter?** A functor from a [presented category](https://mathstruct.org/CategoryTheory-ML-Wiki/Presentation-of-a-Category) respects its equations. Take a square whose two routes from top left to bottom right are equal. No functor to the free square fixing the four corners exists. Each side has just one possible image, yet the two composite paths there are distinct.

**How can a function become a matrix?** For $f:\{1,2,3\}\to\{1,2\}$ with values $(2,1,2)$, put a 1 in column $f(i)$ of row $i$. Let $g$ swap 1 and 2. Using rows for inputs gives
$$
M_f M_g=
\begin{pmatrix}0&1\\1&0\\0&1\end{pmatrix}
\begin{pmatrix}0&1\\1&0\end{pmatrix}
=\begin{pmatrix}1&0\\0&1\\1&0\end{pmatrix}.
$$
Read off $(1,2,1)$, just $g\circ f$. In general the only contributing index in $\sum_j (M_f)_{ij}(M_g)_{jk}$ can be $j=f(i)$, giving 1 precisely for $k=g(f(i))$. Identities give identity matrices. This defines a functor from finite ordinals with all functions to [matrices](https://mathstruct.org/CategoryTheory-ML-Wiki/Prop-of-Matrices) over the natural numbers with row-vector composition. See [[Functors in code|the Julia construction]].

For examples involving graphs, databases, programming and topology, see [[Functor examples by construction]]. Between [monoids](https://mathstruct.org/CategoryTheory-ML-Wiki/Monoid) viewed as one-object categories the two laws say exactly that the arrow map preserves the unit and multiplication.

## Properties

### What survives translation?

If $u$ has inverse $v$, then $Fv\circ Fu=F(v\circ u)=F(1)=1$ and likewise $Fu\circ Fv=1$. Thus functors preserve isomorphisms. For example, isomorphic directed graphs have bijective vertex sets. Different vertex counts rule out an isomorphism. **Equal counts do not prove one**. A single isolated vertex and a vertex with a loop have the same vertex count.

The functor to the terminal category collapses every object and arrow. In the other direction a functor from the terminal category picks one object and need not hit the others. Functors can model one category inside another, and a [natural transformation](https://mathstruct.org/CategoryTheory-ML-Wiki/Natural-Transformation) compares two such functors with common domain and codomain.

### Why functors compose

Given $F:C\to D$ and $G:D\to E$, define $GF$ by $x\mapsto G(Fx)$ and $f\mapsto G(Ff)$. Then
$$
G(F(1_x))=G(1_{Fx})=1_{GFx},\qquad
G(F(s\circ r))=G(Fs\circ Fr)=GFs\circ GFr.
$$
Associativity and the unit laws hold on objects and arrows by ordinary function composition. Small categories and functors therefore form the [category of categories](https://mathstruct.org/CategoryTheory-ML-Wiki/Category-of-Categories), called `KittenC` in Kittenlab. See [Exercise 3.43](https://mathstruct.org/CategoryTheory-ML-Wiki/Exercises/7S-Chapter-3-Exercises#exercise-343).

### Which extra properties matter?

- **Full** and **faithful** mean respectively surjective and injective on each hom-set. **Essentially surjective** means every target object is isomorphic to an image. Together these characterize [equivalence](https://mathstruct.org/CategoryTheory-ML-Wiki/Equivalence-of-Categories) in the usual setting with choice. The [Yoneda embedding](https://mathstruct.org/CategoryTheory-ML-Wiki/Yoneda-Embedding) is fully faithful.
- A map of generating graphs into the underlying graph of a category extends uniquely from the [free category](https://mathstruct.org/CategoryTheory-ML-Wiki/Free-Category). A [diagram](https://mathstruct.org/CategoryTheory-ML-Wiki/Diagram) of shape $J$ in $C$ is a functor $J\to C$.
- Preserving all small [limits](https://mathstruct.org/CategoryTheory-ML-Wiki/Limit) is called continuity, preserving all small [colimits](https://mathstruct.org/CategoryTheory-ML-Wiki/Colimit) cocontinuity. [Right adjoints preserve limits](https://mathstruct.org/CategoryTheory-ML-Wiki/Right-Adjoints-Preserve-Limits) wherever they exist.
- [Monoidal functors](https://mathstruct.org/CategoryTheory-ML-Wiki/Monoidal-Functor) carry additional tensor and unit data. [Strength](https://mathstruct.org/CategoryTheory-ML-Wiki/Functorial-Strength) connects a functor with the ambient tensor and [enrichment](https://mathstruct.org/CategoryTheory-ML-Wiki/Enriched-Functor). In the usual total, lawful Haskell model, `strength (e, xs) = fmap (\x -> (e, x)) xs` supplies product strength. A class declaration alone does not establish its laws.

## Implementations

[[Functors in code]] compares Julia's generator maps, Lean's composition operator and Haskell's nested `fmap`. Check the setup and verification limits before running the excerpts.

## Sources

The railway example, counterexample with a loop and numerical matrix product are editorial. The quotations and source locators below follow the original wiki. DaoFP is Milewski’s *The Dao of Functional Programming*, CTfS is Spivak’s *Category Theory for Scientists*, and 7 Sketches is Fong and Spivak’s *An Invitation to Applied Category Theory*.

"If categories distill the essence of structure, then functors are mappings that preserve this structure" (DaoFP). Kittenlab: "category theory is all about studying the objects of a category by studying the morphisms between them; so the study of functors — the morphisms between categories — is critical."

> Sources: 7 Sketches Definition 3.35, Examples 3.36, 3.38, 3.41, 3.42, Exercises 3.37, 3.39, 3.40, 3.43; Kittenlab Lecture 4 ("Functors"), 5, 6; DaoFP §8.2 ("Functors between categories"), §8.3 ("Functors in Programming"), §8.5; the enriched version is [Enriched Functor](https://mathstruct.org/CategoryTheory-ML-Wiki/Enriched-Functor); CTfS §4.1.2 (Definition 4.1.2.1, Examples 4.1.2.2–4.1.2.35), Remark 4.1.2.23

[Migration source](https://github.com/MathStruct/CategoryTheory-ML-Wiki/blob/e964b706a28f383fbccb7cb52cbf549a4298a58c/wiki/Functor.md)
