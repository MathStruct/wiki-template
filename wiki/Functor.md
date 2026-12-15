---
id: ct.functor
requires: []
title: "Functor"
kind: concept
status: draft
---

**If I tell you where every station goes on a new map, have I told you where every journey goes?** Imagine two express lines between the same stations. A translation has to choose which line represents a trip. It also has to agree with itself when a trip is split into legs.

[[Two functors with the same object map|See a two-station example]] · [[Functor#Definition|Jump to the laws]]

## Definition

For categories $C,D$, a functor $F:C\to D$ assigns each object $x$ an object $Fx$ and each arrow $f:x\to y$ an arrow $Ff:Fx\to Fy$. It preserves identities and composition. For $f:x\to y$ and $g:y\to z$,
$$
F(1_x)=1_{Fx},\qquad F(g\circ f)=Fg\circ Ff.
$$
In the left-to-right notation of the MathStruct wiki, the second law reads $F(f\mathbin{;}g)=Ff\mathbin{;}Fg$.

## When are stations enough?

In a preorder viewed as a category, each ordered pair has at most one arrow. A proposed object map must still send comparable pairs in the correct direction. Once it does, there is no choice left for arrows. This is why functors between preorders are monotone maps.

[Existing MathStruct note and further examples](https://github.com/MathStruct/CategoryTheory-ML-Wiki/blob/e964b706a28f383fbccb7cb52cbf549a4298a58c/wiki/Functor.md) · [Spivak, §4.1.2](https://arxiv.org/abs/1302.6946)
