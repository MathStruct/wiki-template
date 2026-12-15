---
id: debate.odds
requires: []
title: "Judge odds"
kind: concept
status: draft
aliases: [Odds for zero, Pinned partition sums]
---

## Definition

Take a finite simple undirected graph of binary claims with strictly positive vertex tables $U_v$ and edge tables $W_{uv}$. A transcript $S$ is a set of visible vertices containing target $t$. Let $E(S)$ contain exactly the edges with both endpoints visible.

$$
Z_{S,i}=\sum_{s:S\to\{0,1\},\ s_t=i}
\prod_{v\in S}U_v(s_v)
\prod_{uv\in E(S)}W_{uv}(s_u,s_v).
$$

The judge's odds for **zero** are $O(S)=Z_{S,0}/Z_{S,1}$.

## Properties

Strict positivity gives $0<O(S)<\infty$. Multiplying all entries of any one visible table by the same positive constant leaves the odds unchanged because both sums acquire the same factor. A tie means $O=1$. The probability of zero under the normalized visible model is $O/(1+O)$.

## Intuition

**How does the judge combine competing explanations?** Multiply the local weights of each possible story, then add the weights of stories that give the same answer. [[A verdict flips|Try four rows by hand]].

## What changes on a reveal?

New tables enter the product and new bits enter the sum. A hidden vertex contributes no table. Marginalizing that vertex in the full model would already include its influence. This distinction matters when implementing a reveal in a probabilistic library.

[Source, pinned sums](https://github.com/uzum4ke/FactorGraphDebateInCohomology/blob/2b19ac7e8ae85d9143af23b8cbbc968f821e4636/paper/manuscript.tex#L243-L261) · [[Debate reading guide]]
