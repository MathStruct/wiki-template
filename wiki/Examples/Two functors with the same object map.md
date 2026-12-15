---
id: ct.parallel
requires: []
title: "Two functors with the same object map"
kind: example
status: draft
---

Take two objects $A,B$ and one nonidentity arrow $f:A\to B$. In the destination take $X,Y$ and two distinct parallel arrows $p,q:X\to Y$, with no other nonidentity arrows.

Fix $A\mapsto X$ and $B\mapsto Y$. How many [[Functor|functors]] extend these choices?

**Two.** Send $f$ to $p$ or to $q$. Identities have forced images. Every composable pair includes an identity, so the unit laws verify composition for both choices.

**Change one detail.** Replace $p,q$ by a single arrow pointing from $Y$ to $X$. Now there are zero extensions. The required arrow type is empty.

Based on the exercise cited in [MathStruct's Functor note](https://github.com/MathStruct/CategoryTheory-ML-Wiki/blob/e964b706a28f383fbccb7cb52cbf549a4298a58c/wiki/Functor.md), Seven Sketches 3.40. The reversed-arrow variation is editorial.
