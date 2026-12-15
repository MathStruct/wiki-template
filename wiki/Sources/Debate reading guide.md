---
id: debate.guide
requires: []
title: "Debate reading guide"
kind: source
status: draft
---

# Heckett’s Factor-Graph Debate in Relative Cohomology

Conor Sheridan · [Manuscript](https://github.com/uzum4ke/FactorGraphDebateInCohomology/blob/2b19ac7e8ae85d9143af23b8cbbc968f821e4636/paper/manuscript.tex) · [Statement index](https://github.com/uzum4ke/FactorGraphDebateInCohomology/blob/2b19ac7e8ae85d9143af23b8cbbc968f821e4636/paper/statements.json)

| If you're asking… | Read | Source landmark |
|---|---|---|
| What does the judge learn? | [[A verdict flips]] | Introduction |
| What is summed? | [[Judge odds]] | Equation labelled `eq:pinned` |
| How far can a preference move? | [[When does a reveal flip the verdict]] | Example `ex:hidden-field` |
| Why look at paths? | [[Path parity and monotone revelation]] | Theorem B |
| Where does cohomology enter? | [[Relative cohomology of the judge]] (planned) | Theorem A |

## Formalization

[FactorGraphDebate.Graph.theoremB](https://github.com/uzum4ke/FactorGraphDebateInCohomology/blob/2b19ac7e8ae85d9143af23b8cbbc968f821e4636/FactorGraphDebateInCohomology/TheoremB.lean#L99-L110) packages equivalences on a graph with connected pins and an explicit `AllEdgesOnPaths` hypothesis. Check how the manuscript restricts to path support before identifying this directly with the full-model result. The source comment points separately to strict movement. Declaration inspected, build not run.

## Question for Conor

Could you mark the step where a reader can safely discard edges outside the path support for the balance test? Which Lean declaration would you link there?

## Proposed MathStruct experiment

Enumerate all four assignments and compute their weights by hand. Compare a model containing just the target with one containing both variables, then condition the second on the neighbour being zero. Expected odds are 3/4, 5/4 and 9/4 respectively. This is a proposed test for Lenticulum, with no assumption about its current API.
