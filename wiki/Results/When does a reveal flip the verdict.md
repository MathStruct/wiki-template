---
id: debate.threshold
requires: []
title: "When does a reveal flip the verdict"
kind: result
status: draft
---

The judge can move toward zero and still prefer one. How big a head start can one have before the neighbour fails to overturn it?

## Statement

Keep the neighbour and agreement weights of [[A verdict flips]]. Allow arbitrary positive target weights $(a,b)$ with $r=a/b<1$. The reveal flips the winner exactly when $3/5<r<1$.

## Derivation

The neighbour contributes $3·3+1·1=10$ to the multiplier for zero and $3·1+1·3=6$ for one. Thus [[Judge odds]] change from $r$ to $10a/(6b)=5r/3$. For zero to win we need $5r/3>1$.

| Initial odds | Final odds | Outcome |
|---|---|---|
| $1/2$ | $5/6$ | Still one |
| $3/5$ | $1$ | Tie |
| $3/4$ | $5/4$ | Now zero |

Here the direction is fixed for this one reveal. [[Path parity and monotone revelation]] asks a stronger question across transcripts and strengths.

[Source, one-edge example](https://github.com/uzum4ke/FactorGraphDebateInCohomology/blob/2b19ac7e8ae85d9143af23b8cbbc968f821e4636/paper/manuscript.tex#L263-L269)
