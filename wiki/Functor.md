---
id: ct.functor
requires: []
title: "Functor"
kind: concept
status: draft
tags: [definition, example, theorem, proof, program]
---

**If I tell you where every station goes on a new map, have I told you where every journey goes?** Imagine two express lines between the same stations. A translation has to choose which line represents a trip. It also has to agree with itself when a trip is split into legs.

[[Two functors with the same object map|See a two-station example]] · [[Functor#Definition|Jump to the laws]]

## Definition

For [categories](https://mathstruct.org/CategoryTheory-ML-Wiki/Category) $C,D$, a functor $F:C\to D$ assigns each object $x$ an object $Fx$ and each arrow $f:x\to y$ an arrow $Ff:Fx\to Fy$. It preserves identities and composition. For $f:x\to y$ and $g:y\to z$,
$$
F(1_x)=1_{Fx},\qquad F(g\circ f)=Fg\circ Ff.
$$
In the left-to-right notation of the MathStruct wiki, the second law reads $F(f\mathbin{;}g)=Ff\mathbin{;}Fg$.

```tikz
\usepackage{tikz-cd}
\begin{document}
\begin{tikzcd}
a \arrow[d, "f"'] \arrow[r, maps to] & F(a) \arrow[d, "F(f)"] \\
b \arrow[r, maps to] & F(b)
\end{tikzcd}
\end{document}
```

## Examples

### When are stations enough?

In a preorder viewed as a category, each ordered pair has at most one arrow. A proposed object map must still send comparable pairs in the correct direction. Once it does, there is no choice left for arrows. This is why functors between preorders are monotone maps.


- Functors $\underline{\mathbf{2}} \to \underline{\mathbf{3}}$ are determined by their action on objects (Example 3.36, six of them); in general they are not ([7S Exercise 3.40](https://mathstruct.org/CategoryTheory-ML-Wiki/Exercises/7S-Chapter-3-Exercises#exercise-3.40): $\bullet \to \bullet$ into $\bullet \rightrightarrows \bullet$).
- Functors between [presented categories](https://mathstruct.org/CategoryTheory-ML-Wiki/Presentation-of-a-Category) must respect equations (Example 3.41): none from the commutative square to the free square matching objects.
- Functors between [preorders](https://mathstruct.org/CategoryTheory-ML-Wiki/Preorder) are [monotone maps](https://mathstruct.org/CategoryTheory-ML-Wiki/Monotone-Map) (Example 3.42, Kittenlab Lecture 5); between [monoids](https://mathstruct.org/CategoryTheory-ML-Wiki/Monoid), monoid homomorphisms.
- $F : \mathsf{Fin} \to \mathbf{Mat}$, $f \mapsto$ the 0/1 matrix with $1$ at $(i, f(i))$ (Kittenlab Lecture 4): identities go to identity matrices, and $(AB)_{ik} = \sum_j A_{ij} B_{jk}$ is nonzero exactly when $k = g(f(i))$.
- **Set-valued functors** $\mathcal{C} \to \mathbf{Set}$: [database instances](https://mathstruct.org/CategoryTheory-ML-Wiki/Database-Schema) / [C-sets](https://mathstruct.org/CategoryTheory-ML-Wiki/C-Set) (7 Sketches §3.3.3, Kittenlab Lecture 6) — [graphs](https://mathstruct.org/CategoryTheory-ML-Wiki/Graph), [Petri nets](https://mathstruct.org/CategoryTheory-ML-Wiki/Petri-Net), [port graphs](https://mathstruct.org/CategoryTheory-ML-Wiki/Port-Graph) are all functors out of small [path categories](https://mathstruct.org/CategoryTheory-ML-Wiki/Free-Category). The [hom-functors](https://mathstruct.org/CategoryTheory-ML-Wiki/Hom-Functor) $\mathcal{C}(a, -)$ ("the world according to $a$") and $\mathcal{C}(-, b)$ ("$b$ as seen by the world") are [representable](https://mathstruct.org/CategoryTheory-ML-Wiki/Representable-Functor).
- [Constant Functor](https://mathstruct.org/CategoryTheory-ML-Wiki/Constant-Functor) $\Delta_c$; identity functor; [Free](https://mathstruct.org/CategoryTheory-ML-Wiki/Free-Category) $: \mathbf{Grph} \to \mathbf{Cat}$; forgetful functors $U : \mathbf{Mon} \to \mathbf{Set}$ and free ones $F : \mathbf{Set} \to \mathbf{Mon}$ (Kittenlab Lecture 5/7; [Free-Forgetful Adjunction](https://mathstruct.org/CategoryTheory-ML-Wiki/Free-Forgetful-Adjunction)); [Preorder Reflection](https://mathstruct.org/CategoryTheory-ML-Wiki/Preorder-Reflection); [discrete](https://mathstruct.org/CategoryTheory-ML-Wiki/Discrete-Category) and [codiscrete](https://mathstruct.org/CategoryTheory-ML-Wiki/Codiscrete-Category) functors $\mathbf{Set} \to \mathbf{Preord}$; $\mathcal{P} : \mathbf{Set}^{\mathrm{op}} \to \mathbf{Pos}$ and $\mathcal{P} : \mathbf{Set} \to \mathbf{Pos}$ (Kittenlab Lecture 14); [data migration](https://mathstruct.org/CategoryTheory-ML-Wiki/Data-Migration-Functor) $\Delta_F, \Sigma_F, \Pi_F$.
- In programming (DaoFP §8.3): [endofunctors](https://mathstruct.org/CategoryTheory-ML-Wiki/Endofunctor) `Maybe`, `List` (type constructors with `fmap`), [bifunctors](https://mathstruct.org/CategoryTheory-ML-Wiki/Bifunctor) `(,)`, `Either`, [contravariant functors](https://mathstruct.org/CategoryTheory-ML-Wiki/Contravariant-Functor) `Predicate`, [profunctors](https://mathstruct.org/CategoryTheory-ML-Wiki/Profunctor) `(->)`; "you can think of a data type as a container of values" and `fmap` transforms the contents without changing the shape.

**"A functor is like a conductor of mathematical truth"** (CTfS Introduction). Because functors preserve isomorphisms (CTfS Exercise 4.1.2.21), a theorem in a simple category transports along a functor into a harder one: counting vertices, arrows, loops or connected components are functors $\mathbf{Grph} \to \mathbf{Set}$, so graphs with different counts cannot be isomorphic (CTfS Example 4.1.2.22). More CTfS examples: $U : \mathbf{Mon} \to \mathbf{Set}$ and $\mathbf{Grp} \to \mathbf{Mon}$ (relaxing symmetry to "actions that need not be reversible"); drawing a preorder as a graph, $\mathbf{Preord} \to \mathbf{Grph}$, and reachability $\mathbf{Grph} \to \mathbf{Preord}$; $\mathrm{List} : \mathbf{Set} \to \mathbf{Mon}$ ($\mathrm{List}(f)$ applied to $[1,1,3,5,4,5,3,2,4,1]$ for $f = (a,c,b,a,c)$ is $[a,a,b,c,a,c,b,c,a,a]$); $\mathrm{Paths} : \mathbf{Grph} \to \mathbf{Grph}$; $\mathrm{Ob} : \mathbf{Cat} \to \mathbf{Set}$; points and open sets of a space; the fundamental groupoid $\Pi_1 : \mathbf{Top} \to \mathbf{Grpd}$; topological quantum field theories $\mathbf{Cob} \to \mathbf{Vect}$.

## Properties

- A functor may merge objects and arrows (any category maps to the one-object category $\underline{\mathbf{1}}$) and need not be surjective (a functor from $\underline{\mathbf{1}}$ picks an object). Functors "produce simplified views" — models of $\mathcal{C}$ inside $\mathcal{D}$; a [Natural Transformation](https://mathstruct.org/CategoryTheory-ML-Wiki/Natural-Transformation) compares two such models.
- **Composition** (Kittenlab Lecture 4, [7S Exercise 3.43](https://mathstruct.org/CategoryTheory-ML-Wiki/Exercises/7S-Chapter-3-Exercises#exercise-3.43)): $(G \circ F)(x) = G(F(x))$, $(G \circ F)(f) = G(F(f))$ is a functor: $G(F(\mathrm{id}_x)) = G(\mathrm{id}_{F x}) = \mathrm{id}_{GFx}$ and $G(F(s \circ r)) = G(F s \circ F r) = GFs \circ GFr$. With identity functors this makes the [Category of Categories](https://mathstruct.org/CategoryTheory-ML-Wiki/Category-of-Categories) $\mathbf{Cat}$ (Kittenlab's `KittenC`).
- Full, faithful, essentially surjective functors; [Equivalence of Categories](https://mathstruct.org/CategoryTheory-ML-Wiki/Equivalence-of-Categories); [Yoneda Embedding](https://mathstruct.org/CategoryTheory-ML-Wiki/Yoneda-Embedding) is fully faithful.
- A functor out of a [Free Category](https://mathstruct.org/CategoryTheory-ML-Wiki/Free-Category) is determined freely by its values on the generating graph (Kittenlab Lecture 6); a [Diagram](https://mathstruct.org/CategoryTheory-ML-Wiki/Diagram) is a functor $\mathcal{J} \to \mathcal{C}$.
- Functors preserving [limits](https://mathstruct.org/CategoryTheory-ML-Wiki/Limit) are *continuous*, preserving [colimits](https://mathstruct.org/CategoryTheory-ML-Wiki/Colimit) *cocontinuous*; [Right Adjoints Preserve Limits](https://mathstruct.org/CategoryTheory-ML-Wiki/Right-Adjoints-Preserve-Limits).
- [Monoidal functors](https://mathstruct.org/CategoryTheory-ML-Wiki/Monoidal-Functor) additionally respect $\otimes$; [strength](https://mathstruct.org/CategoryTheory-ML-Wiki/Functorial-Strength) relates to [enrichment](https://mathstruct.org/CategoryTheory-ML-Wiki/Enriched-Functor) (every Haskell `Functor` is strong).

## Implementations

[[Functors in code|Julia, Lean and Haskell]] illustrate the same laws.

## Sources

"If categories distill the essence of structure, then functors are mappings that preserve this structure" (DaoFP). Kittenlab: "category theory is all about studying the objects of a category by studying the morphisms between them; so the study of functors — the morphisms between categories — is critical."

> Sources: 7 Sketches Definition 3.35, Examples 3.36, 3.38, 3.41, 3.42, Exercises 3.37, 3.39, 3.40, 3.43; Kittenlab Lecture 4 ("Functors"), 5, 6; DaoFP §8.2 ("Functors between categories"), §8.3 ("Functors in Programming"), §8.5; the enriched version is [Enriched Functor](https://mathstruct.org/CategoryTheory-ML-Wiki/Enriched-Functor); CTfS §4.1.2 (Definition 4.1.2.1, Examples 4.1.2.2–4.1.2.35), Remark 4.1.2.23

[Migration source](https://github.com/MathStruct/CategoryTheory-ML-Wiki/blob/e964b706a28f383fbccb7cb52cbf549a4298a58c/wiki/Functor.md)
