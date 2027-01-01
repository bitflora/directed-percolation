# Directed percolation in 1+1 dimensions

The goal is to extend the low-density series for bond and site directed percolation on the directed square lattice past Jensen's 1999 record of 171 and 158 terms, then sharpen the critical point and exponents and test proposed exact forms.

Literature search completed November 21, 2026. Implementation started the same night:
- an exact ground-truth checker (M0);
- a reimplemented and improved transfer-matrix engine in [enum/](enum/README.md) (M1);
- differential-approximant analysis and the precision-gain gate (M2).

Results so far are in [FINDINGS.md](FINDINGS.md), and the milestone status is at the top of [RESEARCH_PLAN.md](RESEARCH_PLAN.md).

Headline: an independent implementation reproduced Jensen's 1999 results at his own lengths (bond 171, site 158), then extended both series for the first time since 1999. The bond series now reaches 220 terms and the site series 190 terms, all four moments, each verified by an extra prime (F17–F19). Bond: p_c = 0.644700187(2), γ = 2.277732(5), ν∥ = 1.733850(3), 2ν⊥ = 2.193698(7), all agreeing with Jensen; p_c and ν∥ now have half his errors. Site: p_c(site) = 0.70548521(2) from universality, half his error, with every site exponent still converging on the bond value. Building the non-physical singularities into the approximants does not sharpen the estimates (F18). Next to a wall, a new direct series for the mean cluster length (130 terms) gives τ₁ = 1.00012(1), against the conjecture τ₁ = 1 (F14–F16).

Main findings from the literature search (computed results are in [FINDINGS.md](FINDINGS.md), summarized at its top):

- The 1999 record had stood for 27 years; this project has now passed it (F17–F19).
- The published rational conjecture for the bulk exponents is already excluded by 10 to 90 error bars, so the "hidden exact solution" angle is a long shot.
- A sharper near-exact question remains at a wall: τ₁ = 1.00014(2) against the conjecture τ₁ = 1. A direct 130-term series computed here gives τ₁ = 1.00012(1), which disfavours τ₁ = 1 (FINDINGS F14–F16).
- The 1+1 experiments are Couette and pipe flow. The liquid-crystal experiments are 2+1. All measure exponents to about two digits.
- With the 1999 algorithm, this 16 GB machine would reach only about order 179. The new engine needs roughly 6× less memory for the same series, which put order 171 within reach locally: about 12 min per prime for S, μ₀₁, μ₀₂ (u32, `--no-x`, 2.2 GB) and about 23 min per prime for all moments (u16, 2.1 GB working set, while another job used every core). Out-of-core streaming (`--spill`) then took the series past 171 on a single desktop: bond 220 took about 45 h on 12 threads with a 3.7 GB heap, its largest layer (105 GB) on disk (F18).

A short paper draft for submission is in [paper/dp_paper.tex](paper/dp_paper.tex).

Read these files in order:

0. [Findings](FINDINGS.md): what has been computed and verified, with evidence.
1. [Literature review](REVIEW.md): the algorithm, current best values, status of exact-form proposals, competing methods, experiments, novelty, and (section 10) techniques developed since 1999 that could help.
2. [Research plan](RESEARCH_PLAN.md): milestones M0–M7, with a go/no-go gate at M2 and a compute decision at M4.
3. [Annotated bibliography](SOURCES.md): 71 records, each with its inspection level.
4. [Search log](SEARCH_LOG.md): queries, citation sweep, access limits, and remaining checks.
5. [Machine-readable sources](sources.json): the same bibliography.

Code and data:

| Path | Contents |
| --- | --- |
| [enum/](enum/README.md) | `dpenum`, the Rust series engine |
| [analysis/m0_ground_truth.py](analysis/m0_ground_truth.py) | Exact ground truth by three independent methods |
| [analysis/crt.py](analysis/crt.py) | Combine per-prime engine output into verified exact series |
| [analysis/da.py](analysis/da.py), [gate.py](analysis/gate.py), [gate_report.py](analysis/gate_report.py) | Differential approximants, the analysis ensemble, the gate report |
| [analysis/dfinite.py](analysis/dfinite.py) | Search for linear ODEs modulo primes (D-finiteness test) |
| [analysis/aniso_hn.py](analysis/aniso_hn.py) | Haruspicy: exact anisotropic coefficients Hₙ(p) and their cyclotomic denominators (F23) |
| [analysis/aniso_proof_check.py](analysis/aniso_proof_check.py) | Numerical check of the F24 non-D-finiteness proof (diamond residue) |
| [analysis/proof_recheck.py](analysis/proof_recheck.py) | Recheck of the F24–F34 proofs with the standard library only (F36) |
| [analysis/dalg_check.py](analysis/dalg_check.py) | Tests of the theorem on algebraic differential equations (F37) |
| [analysis/nd_bound.py](analysis/nd_bound.py), [nd_mod.rs](analysis/nd_mod.rs), [nd_check.py](analysis/nd_check.py) | N_d(L) ≠ 0 for odd d ≤ 15: explicit bounds, residues modulo 2⁶¹ − 1, and tests of both (F38) |
| [analysis/defect_audit.py](analysis/defect_audit.py) | Effect of the defect-filter fix on the longest series (F39) |
| [analysis/strip_cost.py](analysis/strip_cost.py) | Cost measurements for the ring transfer-matrix route (F23) |
| [results/series/](results/series/) | Verified exact series (JSON) |
| [results/analysis/](results/analysis/) | Analysis outputs |

The analysis tools need the venv at `analysis/.venv` (numpy, mpmath, sympy, python-flint). Create it with `python -m venv analysis/.venv` and `analysis/.venv/Scripts/python -m pip install numpy mpmath sympy python-flint`.

Key prior art: [Jensen 1999, square lattice to 171 terms](https://arxiv.org/abs/cond-mat/9906036), [Jensen 1999, square lattice with a wall](https://arxiv.org/abs/cond-mat/9906037), [Jensen 2004, other lattices](https://arxiv.org/abs/cond-mat/0405504), [Essam, Guttmann and De'Bell 1988, rational conjecture](https://iopscience.iop.org/article/10.1088/0305-4470/21/19/018), [Hinrichsen review](https://arxiv.org/abs/cond-mat/0001070).
