---
id: ct.functor.code
title: Functors in code
kind: example
status: draft
requires: ["[[Functor]]"]
---

Where do objects, arrows and the two laws appear in code? Return to [[Functor#Definition|the definition]].

## Predict before reading

For `[Just 1, Nothing, Just 3]`, what does mapping “add one” through both layers do? The outer list keeps three positions. The inner operation keeps `Nothing` empty. The result is `[Just 2, Nothing, Just 4]`. Compare that with the last line of the Haskell tab.

## Implementations

**Scope.** These adapted excerpts have not been executed in Julia, Lean or GHC here. The Python regression test checks the matrix and list arithmetic only. Original links, setup and expected outcomes follow.

- **Julia** has two independent examples. The first is a sketch using the linked teaching library. Its `Int𝔽Mor` and integer matrices illustrate the mapping rule, while the linked `FinSetC` and `MatC` use different declared arrow types. This does not certify a complete library instance. For inputs `[2,1,2]` with codomain size 2 expect the three rows in [[Functor#Examples|the matrix example]]. The second example uses Catlab 0.16 in a clean session and expects `true`.
- **Lean 4** with Mathlib should elaborate the composite and print declaration types. A successful `#check` would establish name resolution and type information, not a proof about a specific implementation.
- **Haskell** defines its own class, so the import hides Prelude's class and method. Save as `Demo.hs` and try `ghc -fno-code Demo.hs`. A typecheck alone cannot verify the two laws.

````tabs
tab: Julia
**Docs:** [FinCats](https://algebraicjulia.github.io/Catlab.jl/v0.16/apis/categorical_algebra/#Catlab.CategoricalAlgebra.FinCats) · [Categories & functors](https://algebraicjulia.github.io/Catlab.jl/v0.16/apis/categorical_algebra/#Catlab.CategoricalAlgebra.Categories) · [Theories & presentations](https://algebraicjulia.github.io/Catlab.jl/v0.16/apis/theories/) — Kittenlab [Lecture 4](https://algebraicjulia.github.io/Kittenlab.jl/lecture4.html), [Lecture 5](https://algebraicjulia.github.io/Kittenlab.jl/lecture5.html), [Lecture 6](https://algebraicjulia.github.io/Kittenlab.jl/lecture6.html)

**Builds on:** [Category](https://mathstruct.org/CategoryTheory-ML-Wiki/Category) (`Category`, `FinSetC`), [Function](https://mathstruct.org/CategoryTheory-ML-Wiki/Function) (`Int𝔽Mor`), [Prop of Matrices](https://mathstruct.org/CategoryTheory-ML-Wiki/Prop-of-Matrices) (`MatC`) — run those notes' Julia code first.
```julia
# Kittenlab src/Functors.jl
abstract type Functor{C<:Category, D<:Category} end
# ob_map(F::Functor{C,D}, x::ObC)::ObD
# hom_map(F::Functor{C,D}, f::HomC)::HomD
# Laws: dom(d, hom_map(F,f)) == ob_map(F, dom(c,f)); codom likewise;
#       compose(d, hom_map(F,f), hom_map(F,g)) == hom_map(F, compose(c,f,g));  id(d, ob_map(F,x)) == hom_map(F, id(c,x))

# Kittenlab Lecture 4: Fin → Mat, a function f:{1..n}→{1..m} to an n×m 0/1 matrix
struct FinToMat <: Functor{FinSetC, MatC} end
ob_map(::FinToMat, n::Int) = n
function hom_map(::FinToMat, f::Int𝔽Mor)
  M = zeros(Int, f.dom.n, f.codom.n)
  for i in 1:f.dom.n; M[i, f(i)] = 1; end
  M
end
```
Catlab version (run in a fresh Julia session — Catlab exports its own `compose`, `id`, `FinFunction`, …):
```julia
# Catlab: a functor between finitely presented categories, given by generator maps
using Catlab
@present SchDDS(FreeSchema) begin State::Ob; next::Hom(State, State) end
F = FinFunctor(Dict(:V => :State, :E => :State),
               Dict(:src => id(SchDDS[:State]), :tgt => :next),
               FinCat(SchGraph), FinCat(SchDDS))       # Gr → DDS from 7 Sketches §3.4.1
is_functorial(F)   # true
```
tab: Lean
```lean
import Mathlib
open CategoryTheory
variable {C : Type} [Category C]
#check CategoryTheory.Functor    -- structure: obj, map, map_id, map_comp; notation C ⥤ D
example {C D E : Type} [Category C] [Category D] [Category E] (F : C ⥤ D) (G : D ⥤ E) : C ⥤ E := F ⋙ G
#check (Functor.id : C ⥤ C)
-- monotone maps as functors between preorders
#check @Monotone.functor
```
tab: Haskell
```haskell
module Demo where
import Prelude hiding (Functor(..))

-- DaoFP §8.3: endofunctors of Hask
class Functor f where
  fmap :: (a -> b) -> (f a -> f b)
  -- laws: fmap id = id; fmap (g . f) = fmap g . fmap f

instance Functor Maybe where
  fmap _ Nothing  = Nothing
  fmap g (Just a) = Just (g a)

newtype Identity a = Identity a
instance Functor Identity where fmap g (Identity a) = Identity (g a)

data Const c a = Const c                       -- the constant functor Δ_c
instance Functor (Const c) where fmap _ (Const c) = Const c

newtype Compose g f a = Compose (g (f a))      -- functor composition
instance (Functor g, Functor f) => Functor (Compose g f) where
  fmap h (Compose gfa) = Compose (fmap (fmap h) gfa)
```
````

[Original snippets, lines 48–111](https://github.com/MathStruct/CategoryTheory-ML-Wiki/blob/e964b706a28f383fbccb7cb52cbf549a4298a58c/wiki/Functor.md#L48-L111)
