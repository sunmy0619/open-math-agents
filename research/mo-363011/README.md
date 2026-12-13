# Algebraic independence of two powers at the Omega constant, assuming Schanuel's bound

A local deduction by [sunmy0619](https://github.com/sunmy0619), with OpenAI Codex (gpt-6.3-astra). 13 December 2026. This note concerns [MathOverflow 363011](https://mathoverflow.net/questions/363011) and [the corresponding Left to Solve problem](https://lefttosolve.com/p/mo-363011).

## Claim and scope

Let $w>0$ satisfy $w e^w=1$. Put $L=\log 2$, $A=\exp(-\pi w/2)$ and $B=2^w$. On the principal branch $i^{iw}=A$, since $\operatorname{Log}i=i\pi/2$.

**Assume the complex Schanuel bound.** Then $w,L,\pi,A,B$ are algebraically independent over $\mathbb Q$. In particular the two powers are algebraically independent even over $\mathbb Q(w,L,\pi)$, and each is transcendental.

The input is the statement of [Theorem 1.1 in the OpenAI preprint](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L151-L165). For any rationally linearly independent tuple $z=(z_1,\ldots,z_m)$ it gives

$$
\operatorname{trdeg}_{\mathbb Q}\mathbb Q(z_1,\ldots,z_m,e^{z_1},\ldots,e^{z_m})\ge m.
$$

[Omega.lean](Omega.lean) takes this bound as an explicit parameter. Its type matches the [exported theorem in the upstream project](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/Schanuel.lean). The local check covers the deduction from this premise. The upstream development was not rebuilt here. The general bound is entirely credited to its cited source.

## Proof

First $w$ is transcendental. Indeed, a nonzero algebraic $w$ would have transcendental exponential by Hermite–Lindemann, whereas $e^w=1/w$. See also [Zudilin](https://arxiv.org/abs/2004.11029). The one-variable Schanuel bound suffices for the same step in Lean.

If $nw=mL$ for integers $n>0,m$, then $w^{-n}=2^m$, impossible. Thus $w,L$ are linearly independent over $\mathbb Q$, as are $w,L,i\pi$ by taking imaginary parts. Their exponentials are $1/w,2,-1$. Schanuel's bound in dimension three therefore gives algebraic independence of $w,L,\pi$. Adjoining $i$ changes no transcendence degree, and it lets us pass between $i\pi$ and $\pi$.

Now consider the tuple

$$
(w,L,i\pi,Lw,-\pi w/2).
$$

The imaginary part of any rational linear relation removes the $i\pi$ term. What remains is a polynomial relation on $w,L,\pi$ supported on the four distinct monomials $X,Y,XY,XZ$. Its coefficients must vanish. Thus the five arguments are linearly independent over $\mathbb Q$.

Their exponentials are $1/w,2,-1,B,A$. Both the arguments and their exponentials belong to $\mathbb Q(w,L,\pi,A,B,i)$. By Schanuel in dimension five this field has transcendence degree at least five. Removing the algebraic generator $i$ leaves five generators of transcendence degree five. This proves the claim.

## Reproduction

Use Lean and Mathlib 4.24.0. Run `lake env lean Omega.lean` in a matching Mathlib project. The final commands print the types and axiom dependencies of the principal-value identity, five-element result, two-element result, individual transcendence statements and exact irrationality target. The explicit Schanuel parameter appears in theorem types, not in the axiom list. This checks a conditional result only. The independent extension of the coefficient field to $\mathbb Q(w,L,\pi)$ follows on paper by the tower law.
