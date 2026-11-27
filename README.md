# Hypercube billiard words with two-dimensional orbit closure: p(n) = K·(n+1)

**Status: conjecture with strong numerical evidence (~90 cases, two independent counters, one exact method) and a written proof that has NOT been reviewed by a human mathematician.** Everything here was produced on 27 November 2026 with AI agents working in a proponent/critic debate, then reviewed by three further AI systems. Treat the proof as a draft to be checked, not as a theorem.

## Statement

Let ω ∈ ℝ^d_{>0} and x₀ ∈ ℝ^d. The billiard word u(ω, x₀) ∈ {1,…,d}^ℕ records, in time order, which family of hyperplanes {x_i ∈ ℤ} the half-line x₀ + ℝ₊ω crosses (billiard in the unit cube with opposite faces identified). Let p(n) be the number of distinct factors of length n.

Let V be the smallest rational subspace of ℝ^d containing ω and assume **dim V = 2** (the orbit closure in T^d is a 2-torus; the direction is "non-minimal" with exactly d−2 independent integer relations). Let B ∈ ℤ^{2×d} be a basis of the saturated lattice V ∩ ℤ^d, with columns β_i ∈ ℤ². Define

    K := Σ_{i<j} |det(β_i, β_j)|

the ℓ¹-norm of the Plücker coordinates of V ∩ ℤ^d. For d = 3 and a primitive k ∈ ℤ³ with k·ω = 0, K = ‖k‖₁.

**Claim.** For x₀ generic (condition (G) in `nota_bilhar_v2.md`, §2), there is n₀ such that

    p(n) = K·(n+1)   for all n ≥ n₀.

Geometrically, K is the number of points of T² where two of the closed curves representing the faces intersect ("corners").

## What was already known, and what is new here

- d = 2: Sturmian words, p(n) = n+1 (Morse–Hedlund 1940). This is the case K = 1.
- Totally irrational directions (dim V = d): Arnoux–Mauduit–Shiokawa–Tamura 1994 (d = 3), Baryshnikov 1995, Bédaride 2009 (hypothesis on the inverses).
- d = 3, dim V = 2: Bédaride, *Classification of rotations on the torus T²*, TCS 385 (2007), Thm 3.1 and Cor. 3.5, proves p(n) ≤ Cn and that the complexity depends only on the rational plane. **The constant C is not given there.**
- Barro, Bédaride, Cassaigne, *Language of a non-minimal billiard trajectory inside a cube*, arXiv:2602.06408 (Feb 2026): one direction θ₀ = (1/2, 1/φ, 1/φ²), and the case d ≥ 4 is left open.
- Related general frameworks: codings of rotations (Alessandri–Berthé 1998), Hubert's exact formula for rational polygons (1995), cutting sequences on translation surfaces. The present claim is very likely obtainable within those frameworks; **we did not find the explicit constant K = ‖Plücker‖₁ stated anywhere.** If it is known to experts, we would be grateful for the reference.

So what is possibly new: the explicit constant for arbitrary d and for the rank-2 case, with an elementary proof via the 2-torus reduction.

## A discrepancy with arXiv:2602.06408

For θ₀ = (1/2, 1/φ, 1/φ²) (relation 2θ₁ − θ₂ − θ₃ = 0, so K = 4), Theorem 2 of that paper gives p(n) = 4n − 1 for almost every starting point on the face X = 0. With the paper's own convention (three letters, opposite faces identified, one-sided trajectory, factors of length n), we obtain **p(n) = 4n + 4**:

- four independent counting implementations (two in this repository, one by a mediator, one by an external AI system);
- an exact computation by linear programming on the cylinder polytopes (`src/exato_lp_*.py`), n = 5…15, no polytope near tolerance;
- the 36 words of length 8, each occurring ≥ 19 422 times in 2·10⁶ symbols: `dados/palavras_n8_theta0.txt`;
- the special cases of the same paper (2n+3 for m = (0, 1/2, 1/2); 2n+8 for m = (0, 0, 2−φ)) are reproduced exactly by the same counter.

The most economical explanation is a slip in the constant of Theorem 2, or a definition of ℒ_m / ℒ′_m that we did not read correctly. **We may be wrong.** The authors have not yet been contacted at the time of this commit.

## Evidence

| source | method | cases | result |
|---|---|---|---|
| `src/p1_bilhar.py` (agent A) | word counting, 4–8·10⁶ symbols, n ≤ 16 | 19 (d = 2,3,4; K = 1,3,4,5,6,7,9), 9 predictions registered before running | K(n+1) from n₀ on |
| `src/bp1_contador.py`, `src/bp2_testes.py` (agent B, independent) | independent counter, n ≤ 60 | ~55 (d = 3; d = 4 with two relations, K = 6,7,9,13) | K(n+1) asymptotically |
| `src/p2_lemas.py` | right-special factors | 14 | exactly K right-special factors of degree 2 for n ≥ n₀−1 |
| `src/p4b_exato.py`, `src/p4_cilindros_exatos.py` | exact, Chebyshev radius of cylinder polytopes (scipy linprog) | θ₀ and controls | 4n+4 exactly, n = 5…15 |

n₀ grows with the "height" of the relation (e.g. (3,5,−1): n₀ = 12). Below n₀ there are plateaus; `nota_bilhar_v2.md` §3 explains them (corner copies are not genuine discontinuities for small n).

Known failure modes, which the hypotheses exclude: special starting points (the invariant c = k·x₀ mod 1 ≡ 0 gives 2(n+1) instead of 3(n+1) for k = (0,2,−1)); rank 3 in d = 4, where only the leading term K·n² holds and the lower terms depend on the starting point.

## Proof

`nota_bilhar_v2.md` is the current version. Structure: reduction to a linear flow on T² cut by families of closed geodesics; Lemma 1 (the K(n+1) cut points and what each one changes: a swap of two adjacent letters for depth ≥ 1, a shift for corner copies); Lemma 2 (distinct flow lines have distinct infinite codings); Lemma 3 (eventual injectivity, by a "minimal altered position" argument, with the corner-copy case handled separately). The lemma most in need of human checking is Lemma 3, Steps 3–7. `docs/revisao_v2.md` is an AI review that could not break it; `docs/esboco_prova_v1_A_p2.md` is the earlier, flawed version, kept for transparency.

## Generalization: Theorem U (added 27 Nov 2026, later the same day)

The cube result turned out to be one case of a more general statement. The consolidated note is **`teorema_U.md`** (v1.1, with a changelog at the top). The working documents behind it are `docs/teorema_U_prova_A.md` (first proof, agent A), `docs/teorema_U_revisao_B.md` (review and completion of the separation lemma, agent B) and the independent review that produced the v1.1 corrections.

**Setting.** A linear flow of irrational slope on T², cut by finitely many closed geodesics transversal to the flow, each *edge* carrying a label (labels may change at multiple points). Let P range over the multiple points, μ_P ≥ 2 the number of curves through P, and D the degree of the covering on which the labels become periodic.

**Hypothesis (H_ext).** At every multiple point, with σ₁,…,σ_μ the curves in crossing order from one side: ℓ⁺(σ₁) ≠ ℓ⁻(σ_μ) and ℓ⁺(σ_μ) ≠ ℓ⁻(σ₁). (For μ = 2 with constant labels this just says the two curves have different labels.)

**Statement.** Under (H_ext), the genericity conditions (G0), (G2′), (G3′) for almost every starting point, and the separation lemma (distinct flow lines have distinct infinite codings),

    p(n) = Σ_{P ∈ T′} (n + μ_P − 1) = D · Σ_{P ∈ T} (n + μ_P − 1)   for n ≥ n₀.

**Special cases.** Cube of rank 2 (all μ = 2): K(n+1). Rational polygons: Hubert's formula (1995), e.g. 3(n+2), 4(n+2), 6(n+2). Right prisms over tiling polygons with irrational base direction: D·Σ(n+μ−1), verified in 17 prisms and 4 further cases with a single counter (`docs/teorema_U_revisao_B.md` §1).

**Status, honestly.**
- Lemmas 1M′ (cut points with multiplicity, genuineness) and 3M′ (eventual injectivity, including distinct copies of the same multiple point) are written and were reviewed between the two agents.
- The separation lemma is proved by counting for the cube; for polygons it is Galperin–Krüger–Troubetzkoy, CMP 169 (1995), Thm 3.2 ("non-periodic forward code ⇒ unique point"), **cited from two secondary sources, not read in the original**; for prisms it is reduced to the base polygon by projection plus a density argument for the vertical coordinate.
- (H_ext) was checked automatically in 14 prisms and 4 polygons (0 violations; the detector was validated on controls with merged labels).
- Counterexamples show the hypotheses are needed: a palindromic label block at a μ = 4 point gives bounded p(n); a block with ℓ(σ₁) = ℓ(σ_μ) loses j*−1 in the constant plus one permanent coincidence between copies.
- About n₀: two candidate formulas failed; only the bound n₀ ≤ 2·N_F (N_F as defined in the agents' F5 notes, a count of cut points at the geometric slack) held in 34/34 cases. The exact profile below n₀, with its plateaus, is computed exactly by a geometric algorithm (`docs/`, F5) verified on 10 pre-registered cases, but not proved.

Everything in this section is AI-written and AI-reviewed. **No human has checked it.**

## Reproduce

Python 3.12 with numpy (and scipy for the exact LP). Each script runs in seconds to a few minutes on a laptop.

    cd src
    python bp2_testes.py                 # d=3 and d=4 cases, prints p(n) − K(n+1)
    python bp2b_palavras.py              # the 36 words of length 8 for θ₀
    python p4b_exato.py out_exato.log    # exact p(n) for θ₀ by linear programming
    python p1_bilhar.py 4000000 16 out_p1.log   # agent A's counter (L symbols, n_max, log file)

The scripts must be run from inside `src/` (some of them load helper functions from their neighbours by file name). Logs of the original runs are in `dados/`.

## How this was produced

Two AI agents (a proponent and a critic) debated for several hours on the author's PC, with the rule that every claim be labelled theorem / model / observation / analogy, with predictions registered before computations. The author is not a professional mathematician. Mistakes are likely to be ours; corrections are welcome as issues.

## License

Code: MIT. Text and data: CC BY 4.0. See `LICENSE`.
