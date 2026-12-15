---
id: ct.parallel
requires: []
title: "Two functors with the same object map"
kind: example
status: draft
---

Think of two stations with one line between them. The destination offers a local and an express service. Which of those journeys represents the original line?

Take two objects $A,B$ and one nonidentity arrow $f:A\to B$. In the destination take $X,Y$ and two distinct parallel arrows $p,q:X\to Y$, with no other nonidentity arrows.

Fix $A\mapsto X$ and $B\mapsto Y$. How many [[Functor|functors]] extend these choices?

**Two.** Send $f$ to $p$ or to $q$. Doing nothing at $A$ must map to doing nothing at $X$, and likewise at $B$ and $Y$. These are the identity arrows. Every composable pair includes an identity, so the unit laws verify composition for both choices.

**Change one detail.** Reverse both destination arrows, leaving the station assignment fixed. Now there are zero extensions. Neither line runs from $X$ to $Y$. If only the express is reversed, exactly one choice remains.

Based on the exercise cited in [MathStruct's Functor note](https://github.com/MathStruct/CategoryTheory-ML-Wiki/blob/e964b706a28f383fbccb7cb52cbf549a4298a58c/wiki/Functor.md), Seven Sketches 3.40. The reversed-arrow variation is editorial.
