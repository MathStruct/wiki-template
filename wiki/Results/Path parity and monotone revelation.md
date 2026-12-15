---
id: debate.parity
requires: ["[[Judge odds]]"]
title: "Path parity and monotone revelation"
kind: result
status: draft
---

## Statement

Selected equivalence from Theorem B. Let $O(S)$ denote the [[Judge odds|odds for zero]] on visible claims $S$. In the tagged comparison graph, preferred parity is the sum modulo two of the preferred edge differences (0 for agreement, 1 for disagreement). Assume the pins $g,t$ are connected in the full active comparison graph. Here $g$ is the reference fixed at zero and $t$ is the target. Fix the active support and preferred signs. The following are equivalent.

1. Every simple path between the pins has the same preferred parity.
2. There is one $\eta\in\{-1,1\}$ such that for **every** admissible strength vector and **all** transcripts $S\subseteq T$,
$$
0\leq \eta L_S\leq\eta L_T,\qquad L_S=\log O(S).
$$

For common parity $i$, take $\eta=(-1)^i$. Equality is allowed. Conflicting paths defeat the uniform guarantee. A particular choice of weights can still keep the same winner throughout.

## Intuition

**When can we guarantee a direction before choosing the numerical weights?** Look for competing routes from a fixed reference bit $g=0$ to the target $t$.

## Read the paths

Sheridan converts the original tables into a tagged comparison graph. An active edge prefers equal bits (write 0) or unequal bits (write 1). Add those labels modulo two along a path. Two disagreements cancel.

In [[A verdict flips]], the target's own table prefers 1, so the direct route from $g$ to $t$ prefers 1. The neighbour prefers 0 and the pair prefers agreement, so the route through the neighbour prefers 0. This conflict leaves room for a reversal. [[When does a reveal flip the verdict|The numbers decide whether it happens]].

## Check the scope

Use the comparison graph, which includes the reference pin. Inspecting only the original claim graph would miss the direct route in the example. For disconnected pins the paper reports ties on all transcripts.

[Theorem B](https://github.com/uzum4ke/FactorGraphDebateInCohomology/blob/2b19ac7e8ae85d9143af23b8cbbc968f821e4636/paper/manuscript.tex#L869-L903) · [Proof](https://github.com/uzum4ke/FactorGraphDebateInCohomology/blob/2b19ac7e8ae85d9143af23b8cbbc968f821e4636/paper/manuscript.tex#L1010) · [[Debate reading guide#Formalization|Lean scope]] · Planned — [[Tagged comparison graph]]
