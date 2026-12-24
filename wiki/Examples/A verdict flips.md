---
id: debate.flip
requires: []
title: "A verdict flips"
kind: example
status: draft
---

**Could a new claim change the answer even if you never learn its truth value?**

Call the target $t$. Give answer 0 three points and answer 1 four points. So far 1 wins. The odds for zero are $3/4$.

A player introduces a neighbour $v$. It gives 0 three points and 1 one point. Agreement between the two answers earns a multiplier of 3. Disagreement earns a multiplier of 1.

Before calculating, predict which answer benefits from agreement.

| Target $t$ | Neighbour $v$ | Target × neighbour × agreement | Weight |
|---|---|---|---:|
| 0 | 0 | $3×3×3$ | 27 |
| 0 | 1 | $3×1×1$ | 3 |
| 1 | 0 | $4×3×1$ | 12 |
| 1 | 1 | $4×1×3$ | 12 |

Add the rows for each target. Zero gets 30, one gets 24. The new odds are $30/24=5/4$. **Zero wins.**

Why add both rows? The new claim is in play, but both values are still possible. If someone had told us $v=0$, we'd keep only two rows and obtain $27/12=9/4$. That's a different operation.

**Check yourself.** Replace the agreement multiplier by 1. Does zero still win?

> [!solution]- Work it out
> The totals are $3(3+1)=12$ and $4(3+1)=16$. The extra factor cancels. The neighbour needs a way to influence the target.

Next • [[When does a reveal flip the verdict]] · [[Judge odds#Definition|General formula]]

Adapted from [Sheridan's example](https://github.com/uzum4ke/FactorGraphDebateInCohomology/blob/2b19ac7e8ae85d9143af23b8cbbc968f821e4636/README.md#L7-L22). The conditioning comparison and exercise are editorial additions.
