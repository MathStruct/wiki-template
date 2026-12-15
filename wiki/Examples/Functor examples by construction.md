---
id: ct.functor.gallery
title: Functor examples by construction
kind: example
status: draft
requires: ["[[Functor]]"]
---

**What does the functor do to an arrow?** Pick one construction below and try to name that map first. Keep the [[Functor#Definition|two laws]] in view.

## Build a list

The free [monoid](https://mathstruct.org/CategoryTheory-ML-Wiki/Monoid) functor sends a set to lists with concatenation. For $f(1),\ldots,f(5)=(a,c,b,a,c)$ it sends $[1,1,3,5,4,5,3,2,4,1]$ to $[a,a,b,c,a,c,b,c,a,a]$. Mapping elementwise preserves the empty list and concatenation. Applying two functions elementwise equals applying their composite. Forgetting the multiplication goes back to sets via the [free–forgetful adjunction](https://mathstruct.org/CategoryTheory-ML-Wiki/Free-Forgetful-Adjunction).

## Extract a view

- From groups to monoids forget the inverse operation. From monoids to sets forget the multiplication and unit. In both cases the underlying function stays the same. Monoid actions need not act by reversible maps.
- From small categories to sets take objects and send each functor to its object map. An identity functor preserves everything. A [constant functor](https://mathstruct.org/CategoryTheory-ML-Wiki/Constant-Functor) at $c$ sends every arrow to $1_c$.
- From directed [graphs](https://mathstruct.org/CategoryTheory-ML-Wiki/Graph) to sets take vertices, arrows, loops or weakly connected components. A graph map sends a loop to a loop and a connecting zigzag to a zigzag. These are set-valued functors. Taking their cardinalities afterwards gives invariants, the point of Spivak's “conductor of mathematical truth” analogy. See [[Functor#What survives translation?|the one-vertex test]].

## Change the structure

- A graph gives a free path category. Keeping vertices and taking paths as arrows gives the paths graph. A graph map acts edge by edge on paths, including empty paths. Reachability gives a preorder. Conversely a preorder gives a graph with one edge for each related pair.
- [Preorder reflection](https://mathstruct.org/CategoryTheory-ML-Wiki/Preorder-Reflection) keeps only whether an arrow exists. The discrete and indiscrete preorders on a set correspond to the [discrete](https://mathstruct.org/CategoryTheory-ML-Wiki/Discrete-Category) and [codiscrete](https://mathstruct.org/CategoryTheory-ML-Wiki/Codiscrete-Category) constructions.
- The powerset ordered by inclusion gives two different functors into posets. A function $f:X\to Y$ sends subsets forward by direct image and backward by inverse image. The latter has domain $\mathbf{Set}^{op}$.

## Interpret a schema

A [database instance](https://mathstruct.org/CategoryTheory-ML-Wiki/Database-Schema) or [C-set](https://mathstruct.org/CategoryTheory-ML-Wiki/C-Set) assigns sets to schema objects and functions to schema arrows. For a graph, assign vertex and edge sets and two functions from edges to vertices for source and target. [Petri nets](https://mathstruct.org/CategoryTheory-ML-Wiki/Petri-Net) and [port graphs](https://mathstruct.org/CategoryTheory-ML-Wiki/Port-Graph) have related schema presentations. Use the path category of a generating graph, imposing the schema equations when present. [Data migration](https://mathstruct.org/CategoryTheory-ML-Wiki/Data-Migration-Functor) along $F$ uses precomposition $\Delta_F$ and its left and right adjoints $\Sigma_F,\Pi_F$ when they exist.

For locally small $C$, the [Hom functors](https://mathstruct.org/CategoryTheory-ML-Wiki/Hom-Functor) are [representable](https://mathstruct.org/CategoryTheory-ML-Wiki/Representable-Functor). Fix $a$ and postcompose to get $C(a,-):C\to\mathbf{Set}$. Fix $b$ and precompose to get $C(-,b):C^{op}\to\mathbf{Set}$. Given $f:x\to y$, the latter sends $h:y\to b$ to $h\circ f:x\to b$. The input arrow has reversed direction at the level of hom-sets.

## Program with types

In the usual functional programming model, `Maybe` and lists are [endofunctors](https://mathstruct.org/CategoryTheory-ML-Wiki/Endofunctor). Mapping changes values while preserving the container shape. Pairs and `Either` are [bifunctors](https://mathstruct.org/CategoryTheory-ML-Wiki/Bifunctor). A `Predicate` accepts precomposition, hence is [contravariant](https://mathstruct.org/CategoryTheory-ML-Wiki/Contravariant-Functor). The function type `(->)` is a [profunctor](https://mathstruct.org/CategoryTheory-ML-Wiki/Profunctor), contravariant in its input and covariant in its output. Try [[Functors in code]].

## Change spaces

A continuous map sends points forward and pulls open sets back. It sends path classes forward in the fundamental groupoid functor $\Pi_1:\mathbf{Top}\to\mathbf{Grpd}$. In topological quantum field theory a symmetric monoidal functor takes cobordisms to linear maps and gluing to composition.

## Sources

[Original examples, lines 29–37](https://github.com/MathStruct/CategoryTheory-ML-Wiki/blob/e964b706a28f383fbccb7cb52cbf549a4298a58c/wiki/Functor.md#L29-L37) · [[Functor#Sources|Book and lecture locators]]. The explicit precomposition check and qualification about counts are editorial.
