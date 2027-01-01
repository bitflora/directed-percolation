# Findings

Running record of results for the directed percolation study. Each claim lists its evidence. Numbers marked *provisional* come from runs or analyses still in progress.

## Summary of the first night (November 21–22, 2026)

- **Engine.** An independent reimplementation of Jensen's 1999 algorithm, checked against exact ground truth (F1, F2). It adds translation and mirror reductions, exact window trimming and faster bounds (F3). Per prime it needs roughly 6× less memory than the 1999 implementation.
- **Verified exact series:**
  - bond to order 156 for all four moment series (S, μ₀₁, μ₀₂, μ₂₀) (F4);
  - bond to order 171 for all four moment series, Jensen's own length (F10, F11, F12; μ₂₀ added on the second night);
  - site to order 158 for all four moment series, Jensen's own length (F8, F13).

  Jensen reached 171 (bond) and 158 (site).
- **Reproduction of the 1999 results.**
  - At 171 terms (F11), the unbiased p_c, γ, ν∥ and the μ₀₁ and μ₀₂ exponents all agree with Jensen's values within his error bars.
  - At Jensen's p_c, biased approximants give γ, ν∥, 2ν⊥ and γ + 2ν⊥ within his error bars.
  - The ν∥ and 2ν⊥ estimates are stable from 146 to 156 terms.
  - The site critical point from universality is 0.70548522, as he found (F5, F8).
- **Gate (M2) passed.** Estimates of ν∥ and ν⊥ improve about 1.6–2× per 10 extra terms (fits over 90–171 terms), so 200–230 terms should give about one more significant digit (F5, F10, F11).
- **Solvability.** There is no small linear ODE for any of the series (F6). On rings, the poles of the mean cluster size pinch toward p_c and cluster around the bulk non-physical singularities: a first look at the haruspicy route (F9).
- **Second night (November 22–23).** μ₂₀ at 171 terms completes Jensen's set; every unbiased estimate, including 2ν⊥ = 2.1937077 and γ + 2ν⊥ = 4.4714139, agrees with his. The μ₂₀μ₀₂/μ₀₁² critical point (0.6447001905) sits 5 × 10⁻⁹ above the S and μ₀₂/μ₀₁ ones, inside his error bar; this gap is the clearest target for longer series. A split-layer parallel step cut peak memory by about 30% (F12). The site series then reached 158 terms in 1 h 48 min; every site estimate agrees with Jensen's, and biased approximants give p_c(site) = 0.70548521, against his 0.70548522(4) (F13).
- **Wall (M5, F14).** A new direct series for the mean cluster length next to a wall, to 110 terms (3 primes, 37 min each), confirms every entry of the 1996 wall table, including terms that rested on a conjectured closed form. Extended to 120 terms after the memory work (five 31-bit primes, 3.8 GB, about 1 h per prime), biased approximants give τ₁ = 1.00012(3), up from 1.00010(2) at 110 terms (F15). At 130 terms (six 31-bit primes, spilled to disk, about 2 h per prime) K = 2–4 converge to τ₁ = 1.00012(1) (F16). The conjecture τ₁ = 1 is strongly disfavoured, and Jensen's scaling-relation value 1.00014(2) agrees within 0.9σ.
- **Compute decision (M4).** Measured: order 171 for S, μ₀₁ and μ₀₂ takes 12 min per prime with 6 threads and 2.2 GB on this laptop (F11), and parallel efficiency is about 60–75% (F7). Since the out-of-core mode (November 24), memory no longer binds: a spilled run reproduced bond 171 with a 509 MiB peak in 55 min per prime, and order 200 is projected at about 15 h per prime on this laptop (F7). On the new machine (12 threads) order 200 took 70–90 min per prime.
- **Bond to 200 terms (M5, F17).** Eight verified primes; 171 is an exact prefix. All estimates still agree with Jensen. The critical points of S, R1, R2 and μ₂₀ have halved their spread (to 4.9 × 10⁻⁹), and the μ₀₁ and μ₀₂ exponents have converged onto his values, giving p_c = 0.644700186(4), γ = 2.27773(1), ν∥ = 1.733848(6) and 2ν⊥ = 2.19369(2). R2 and μ₂₀ have not settled yet, so p_c, and with it the exponents, is not yet sharper than Jensen's.
- **Bond to 220 terms (M5, F18).** Nine verified primes, about 45 h on 12 threads with block 16. The critical-point spread fell again, to 2.8 × 10⁻⁹, and R2 has started to level off: p_c = 0.644700187(2), γ = 2.277732(5), ν∥ = 1.733850(3), 2ν⊥ = 2.193698(7). p_c and ν∥ now have half Jensen's errors. Three non-physical pairs near modulus 0.47–0.49 are located, including Jensen's −0.226 ± 0.440i to six digits. Building them in (as fixed zeros, or by a Möbius change of variable) does not sharpen R2.
- **Site to 190 terms (M5, F19).** Nine verified primes in 7.6 h; 158 is an exact prefix. Every site exponent keeps closing on the bond value (gaps halved since 158 terms, now below 8 × 10⁻⁵), and imposing the bond ν∥ and 2ν⊥ gives p_c(site) = 0.70548521(2), against Jensen's 0.70548522(4). The site R2 still drifts linearly, so the exponents still come from the bond lattice.
- **Bond analysis closed (F20).** Hyperscaling gives β = 0.276484(4) and z = ν∥/ν⊥ = 1.580755(6), both consistent with Jensen. A second ν⊥ estimator, μ₂₀/S, reproduces R2's high critical point, so the 2.8 × 10⁻⁹ gap is not an artefact of the ratio. The non-physical pairs B and C are in Jensen's table 1 (his less accurate set); the 220-term positions are about 10× sharper.
- **Exact forms (M6, F21).** At 220 terms every published proposal is excluded: S08's rationals by 9–172σ, N08's golden-ratio β by 23σ and τ₁ = 1 by 12σ. A declared search over small rationals and quadratic surds finds only the chance-level number of near matches. The non-physical singularities do carry exact exponents. At the site negative-axis point they are −1/2, 1/2, 3/2 and 1/2 to 2 × 10⁻⁶. Pair A is integer, with logarithms, on both lattices. Pair B is half-integer on both lattices: −13/2, −11/2, −9/2, −11/2, a new result. At every resolved point the four moments step by exactly 1, which is diffusive scaling. The bond negative-axis point is not simple. S01's site pair A has a likely typo in its real part.
- **No small equation (M6, F22).** None of the bond (220 terms), site (190) or wall (130) series satisfies a linear ODE, an algebraic equation or a polynomial ODE within boxes of up to 211, 181 and 121 unknowns. Every order–degree shape was tested modulo two 62-bit primes, and the tool finds planted D-finite, algebraic and Riccati relations at the same length. As in F6, this is a bounded exclusion, not a proof of non-D-finiteness.
- **Haruspicy (M6, F23).** The ring route (F9) costs about ×30 per site, and ring poles cannot carry Rechnitzer's argument anyway. The anisotropic coefficients Hₙ(p) = [qⁿ] S(p, q) can. They are exactly rational with cyclotomic denominators, here computed to n = 20, and a new factor Ψ_k enters at every even n = 2k − 2, the same index as for directed bond animals. F24 proves that this persists for every k.
- **Theorem (M6, F24).** The anisotropic DP mean cluster size S(p, q) is not D-finite in q, nor in p. The proof uses the path-union expansion. Each strand must be both created and absorbed, so Ψ_k first appears at n = 2k − 2. There a single "diamond" graph carries the pole, so nothing can cancel, and Rechnitzer's accumulation criterion applies. The engine confirms the diamond residue for k ≤ 9. The isotropic S(p) remains open. Prior art: Jensen computed the same H₁–H₂₃ and observed the build-up (Guttmann 2000), and a 2005 review only conjectures the DP case. The proof appears to be new.
- **Denominator multiplicities (M6, F25).** For d ≥ 2, the full multiplicity n + 3 − 2d of Ψ_d in Hₙ comes only from "plateau" graphs, which stay at width d between the diamond's rise and fall. Their contribution is explicit, and the bound is attained exactly when a signed count N_d(L) of exclusion-walk moves is nonzero. For even d every term has the same sign, so F23's denominator formula is proved for all even d. For odd d the count oscillates in sign; it is nonzero for every L computed (to 300 for d = 3), but a proof is open and the formula could fail at some large n. Checked against Hₙ to n = 18.
- **Walk formula (M6, F26).** The plateau walks are free fermions after a gauge transformation. N_d(L) is an SU(d) matrix integral, and exactly a signed sum over Young diagrams of f^μ times a GL(d − 1) dimension. For odd d the central elements of SU(d) give N_d(L) ~ K_d L^(−(d²−1)/2) d^L S_d(L mod d), and S_d(r) is proved never zero, with sign (−1)^r sign cos(πr/d). So for each odd d, N_d(L) ≠ 0 at large L (the Laplace step is made rigorous in F38). This is confirmed for d = 3 to L = 602 and for d = 5 from L = 400 to L = 604. A finite window, long for d ≥ 5, remains open.
- **d = 3 (M6, F27).** N₃(L) satisfies a guessed order-6 recurrence, exact for L ≤ 394. Its characteristic roots are 3ω^k (the SU(3) centre), −1 ± 2i (modulus √5, the singular set) and −1. Run forward, N₃(L) ≠ 0 for every L ≤ 4000. A proof needs the recurrence certified and effective asymptotics, which needs SageMath/ore_algebra or Mathematica.
- **d = 3 proved (M6, F28).** N₃(L) ≠ 0 for every L, so F23's denominator formula holds for d = 3 as well as every even d. The proof is computer-assisted: creative telescoping on the boundary-free constant-term form proves an order-7 ODE for G(t), which implies F27's order-6 recurrence. That gives exact values to L = 3000, and rigorous singularity analysis covers every L ≥ 200. Open: odd d ≥ 5.
- **Independent check (M6, F29).** Explicit residues H₁ (rational) and H₂ = A + B√Δ, plus an exact check of the stage-3 certificate identity, prove the d = 3 ODE without the stage-1 and stage-2 ideals.
- **d = 5 (M6, F30).** Fast exact values (Toeplitz determinants) to L = 1500, and an ODE of order 11 and degree 83 guessed with 482 checks to spare. Its singularities are the SU(5) centre ω^k/5, the singular-set points |x| = 4.76 and a degree-58 factor of apparent points. Run forward, N₅(L) ≠ 0 for L ≤ 10000, and rigorous singularity analysis covers L ≥ 10000. So **given the ODE, N₅(L) ≠ 0 for every L**. Creative telescoping does not finish at d = 5 (F30–F31), but **the ODE is now proved (F33)**. The EGF is a sum of Wronskians (F32), whose K-sum telescopes to an order-15 ODE. So **N₅(L) ≠ 0 for every L**, and F23's formula holds for d = 5. (Odd d ≥ 7: see F38.)
- **Walk formulas proved (M6, F34).** The determinantal propagator, the constant-term form, the Toeplitz form and the Young-diagram sum are now proved in full, for every d. This closes the one gap shared by the d = 3 and d = 5 proofs.
- **Proof check (M6, F36).** Every step of the F23–F35 proofs, except the error bounds computed by ore_algebra, was read or recomputed with separate code. No theorem changes, but one case was missing: F25's reduction needs d ≥ 2, so nothing covered the factor 1 − p (d = 1) of F23's formula. It is now proved that 1 − p divides den Hₙ exactly n + 1 times. The strip argument of REVIEW §10.3 cannot prove non-D-finiteness and is corrected, with smaller slips in F21, F24, F26, F30, F32 and F33. F27's recurrence no longer rests on creative telescoping in ore_algebra.
- **No algebraic differential equation (M6, F37).** F24's poles rule out more than D-finiteness. The anisotropic S(p, q) and its moments satisfy no polynomial differential equation in q over ℂ(p), linear or not, and none in p over ℂ(q). Contributed in issue 5; the proof was read step by step and tested numerically. The isotropic S(p) remains open.
- **Odd d to 15 (M6, F38).** F26's Laplace step is now proved with explicit constants, for every odd d. With modular computations to L = 1250000, N_d(L) ≠ 0 for every L when d = 3, 5, 7, 9, 11, 13 and 15, so F23's formula is a theorem for n ≤ 31 and for all n at every d ≤ 16 and every even d. Open: a finite window of L for each odd d ≥ 17. Contributed in issue 6 for d ≤ 11; d = 13 and 15 were added here.
- **Approximant code fixes (December 30, 2026, F39).** Two reported bugs, in the defect filter and in the support count of the non-physical zero locator, are fixed. No unbiased estimate at 220 (bond), 190 (site) or 130 (wall) terms changes, and pairs A, B and C stay put at the quoted precision.
- **Conformal fits recovered (December 31, 2026, F40).** The empty result of F18's Möbius map was a numerical failure: 400 bits could not solve the b = 2 systems, and double-precision root finding lost the critical zero. With both fixed, the mapped R2 and μ₂₀ agree with the unmapped ones, and no quoted estimate changes.
- **Exponents at the non-physical singularities rerun (December 31, 2026, F41).** With the same precision fix, pairs A and B resolve in at least 99% of the approximants at 190 (site) and 220 (bond) terms; on the bond lattice it had been 26–75% at K = 3 and none at K = 2. F21's integer and half-integer exponents stand, and pair B is now also resolved for all four bond moments at 220 terms.

## F1. Independent ground truth for small orders (M0)

[analysis/m0_ground_truth.py](analysis/m0_ground_truth.py) computes the four moment series (S, μ₀₁, μ₀₂, μ₂₀) for bond and site DP in exact integers, three independent ways:

1. inclusion–exclusion over sets of directed paths, for t ≤ 4;
2. the Domany–Kinzel probability transfer matrix;
3. the path-union graph expansion summed row by row, both directly and through the non-nodal reduction.

All three agree to order 15 for bond and site. The fixtures are [analysis/m0_order12.json](analysis/m0_order12.json) and [analysis/m0_order15.json](analysis/m0_order15.json).

The bond series begins S = 1 + 2p + 4p² + 8p³ + 15p⁴ + 28p⁵ + 50p⁶ + 90p⁷ + 156p⁸ + 274p⁹ + ….

Two details of the method had to be pinned down:
- **Sign rule.** The path-union sign is (−1)^(number of vertices with two incoming bonds), for both bond and site, with site weights p per occupied vertex. Inclusion–exclusion confirms this.
- **Site row count.** For site percolation, a non-nodal piece ending at row t can have as few as 2t − 1 new sites. The site calculation therefore needs rows up to (n + 1)/2, one more than the bond rule n/2. Using n/2 rows gives a wrong coefficient at order 9, which the cross-check caught.

## F2. Reimplemented and improved transfer-matrix engine (M1)

[enum/](enum/README.md) is a Rust implementation of Jensen's non-nodal path-union algorithm, with the update rules re-derived independently.

**Additions over 1999:**
- translation reduction, with position moments carried as three polynomials;
- mirror reduction;
- per-state coefficient windows from an interval-cover lower bound;
- 62-bit modular arithmetic.

**Validation:**
- exact agreement with F1 to order 15 (bond and site);
- tight pruning equals no pruning at n = 36–40;
- mirror and no-mirror runs agree, and 1 and 4 threads agree;
- 31-bit and 62-bit runs agree modulo 2³¹ − 1;
- the order-50 series is an exact prefix of the order-70 series;
- the cover-function speedup matches the linear version on 20,000 random point sets.

**Growth:** the peak state count grows by 1.09 per term (single prime, bond):

| n | 60 | 70 | 80 | 90 | 100 | 110 |
| --- | --- | --- | --- | --- | --- | --- |
| peak states | 1,622 | 4,218 | 10,853 | 26,668 | 65,551 | 155,778 |

The rate is 2^(1/8) = 1.0905 per term, the same as Jensen 1999's algorithm. The reductions lower the prefactor, not the growth rate.

**Memory compared with 1999:**
- Order 126 needs 210 MiB, storing three moments as 8-byte residues. Extrapolating at 1.09 per term gives about 10 GB at order 171.
- In Jensen's storage format (one polynomial, 2-byte residues), the same states would need roughly 10 GB / 12 ≈ 0.85 GB, against the 5.5 GB he reports for order 171.
- So the shape, mirror and bound reductions are worth roughly a factor of 6, or about 20 extra terms at fixed memory. This is *provisional*: it extrapolates our measurements and assumes his memory figure is comparable.
- Measured at order 171 (F11): S, μ₀₁ and μ₀₂ with 4-byte residues peaked at 2.2 GB in parallel mode. That is roughly 1.6 GB in streaming mode, allowing for the 40% parallel overhead. Jensen's 5.5 GB covered all four series with 2-byte residues, so the comparison is indicative only.

**Bounds matter most.** Replacing the interval-cover lower bound on bonds already placed with the simple bound 2s multiplies the state count by 4.6 at n = 100.

**Compute environment.** All timings were taken while another project's job (`mixlab`) occupied all 12 logical cores. Only about 3–4 GB of the 16 GB RAM was free. Multithreaded steps ran slower than single-threaded ones under this contention, because every column step waits for the slowest thread. Production therefore runs one process per prime. Absolute times overstate what the machine can do.

## F3. Engine optimization results (M3, partly)

Each change below was verified to give identical series: the order-15 fixture, and exact agreement with the earlier binary at order 70 for bond and site.

| Change | Effect at n = 100 (single prime) |
| --- | --- |
| Interval-cover lower bound on degree already placed, instead of 2s | 4.6× fewer states than the simple bound |
| Mirror reduction | Bound calls 13.7M → 5.8M; time about 1.6–2.8× lower |
| Streaming steps (free each source shard after use) | Peak memory about −30% (no full double buffer) |
| Drop all-zero states | Peak states −15% (bond), −26% (site) |
| Trim each window to its nonzero range at the end of every step | Peak states −21% (bond), −31% (site) combined with the previous row; memory −8% / −19% |
| `--features u32` (31-bit primes) | Memory −42% per run; twice as many primes |
| Binary-search cover | No measurable change under contention |
| 128-bit mask cover (each window a few bit operations; checked against the point-list version on 400,000 random states) | Bound time −25%, total about −10% |
| Single-source targets inherit the source's trimmed lower end plus the degree shift, skipping the past-cover loop | Bound time 5.2 s → 3.3–4.0 s, total about −20%, memory −5% |
| Rejected: lower end 2s + fixed for hashed targets, relying on trimming | Peak memory +62%, no time gain |
| Per-state bookkeeping: 8-bit window ends, 32-bit per-shard offsets | Memory −4% (u32), −9% (u32 `--no-x`) at n = 110 |
| `--features u16` (15-bit primes, Jensen's choice) | At n = 110 with `--no-x`: 9.3 MiB, against 12.2 MiB for u32 and 18.1 MiB for u64; four times the primes of u64 |
| Drop the redundant zero check; copy identity blocks without zero-filling | About −3% (n = 120, idle machine: 30.6 s → 29.7 s) |
| Rejected: `-C target-cpu=native` (AVX2) | About −2–3%; not worth the loss of portable binaries |
| `--park` (opt-in): each state waits in the table of the next column that changes it, so untouched states are never copied | At n = 120: state-steps 54M → 26M, time −11% (30.4 s → 27.2 s), peak memory +46% (104 → 152 MiB). Pending tables keep hash slots and untrimmed windows until they are processed. Use it when time binds. |

**Profile on the idle machine** (bond, n = 120, one prime, single thread, 30.0 s in total):

| Part | Time | Share |
| --- | --- | --- |
| Bound computation (32M calls, 0.26 µs each) | 8.4 s | 28% |
| Rest of the column steps: hashing, accumulation, copies (54M state-steps, 28M of them identity copies) | 17.3 s | 58% |
| Window trimming and compaction (`finish`) | 2.9 s | 10% |
| Row ends | about 1.3 s | 4% |

The next speed-ups worth trying:
- **Make `--park` memory-neutral** by trimming pending tables as they fill.
- **Fewer cache misses** in the target hash.
- **Cheaper bounds** for hashed targets.

**Bound tightness.** A diagnostic mode counts graphs without signs, so nothing cancels.
- Even then, the interval-cover lower bound on degree placed is 1–3 below the true structural minimum for 74% of states at n = 90. The looseness is structural, not cancellation.
- Window trimming after every step already replaces that bound with the exact minimum, so the states *kept* between steps are already near-minimal. A tighter static bound would still save construction-time memory and work, because fewer doomed states would be created and windows would be allocated shorter. It would not change the state count between steps.
- The completion bound is exact on worked examples.
- Further large savings would need a different algorithm, for example the Zbarsky-type sparsification in REVIEW §10.1, not tighter bounds.

**Profile.** With bounds computed twice instead of once, run time rises from 12.2 s to 15.4 s. So hashed-target bounds take about a quarter of the time, and all bounds roughly a third. Hashing, memory traffic and accumulation take the rest.

## F4. Verified bond series to orders 146 and 156

[results/series/bond146.json](results/series/bond146.json) holds the exact S, μ₀₁, μ₀₂ and μ₂₀ series for bond DP on the directed square lattice to order 146 (Jensen 1999 reached 171).

**Verification:**
- The coefficients were reconstructed from four 62-bit primes and checked with the fourth.
- The largest coefficient has 140 bits.
- The independently computed 120-term series (three other primes) is an exact prefix.

**Cost:** each prime took 31 minutes on a single thread with all cores contended, and peaked at 1.19 GB with the v4 binary.

The coefficients cannot be compared term by term with Jensen's, because his series files are not available online. The checks against his series are therefore the critical-point and exponent estimates in F5.

**Extended to order 156.** [results/series/bond156.json](results/series/bond156.json) is the same four series to order 156.
- Reconstructed from seven 31-bit primes and verified (the largest coefficient has 149 bits).
- The 146-term series is an exact prefix.
- No ODE with (k + 1)(d + 1) ≤ 147 exists for any of the four series ([results/analysis/dfinite_bond156.txt](results/analysis/dfinite_bond156.txt)).

## F5. Reproduction of the 1999 estimates and the precision-gain gate (M2)

The 146-term bond series was analysed by [analysis/gate.py](analysis/gate.py) at T = 80, 90, …, 146 terms. Each estimate is the median over inhomogeneous differential approximants of order K = 2 and 3:
- L = 0, 3, 6, 9;
- M = T−10 … T in steps of 2;
- up to two degree assignments per (M, L).

Defective approximants are dropped: another zero of Q_K within 0.002 of x_c, or a real zero in (x_c − 0.05, x_c). The full table is in [results/analysis/bond146_gate_report.md](results/analysis/bond146_gate_report.md).

**Reproduction.** At 146 terms the estimates agree with Jensen's 171-term values:

| Quantity | Series | This work, T = 146 | Jensen 1999, T = 171 |
| --- | --- | --- | --- |
| ν∥ | μ₀₂/μ₀₁ | 1.7338449 (spread 1.6e-6) | 1.733847(6) |
| 2ν⊥ | μ₂₀μ₀₂/μ₀₁² | 2.1937084 (spread 1.9e-6) | 2.193708(4) |
| γ | S | 2.2777184 (spread 4.8e-6) | 2.277730(5) |
| γ + 2ν⊥ | μ₂₀ | 4.471404 (spread 1.1e-5) | 4.471425(15) |
| p_c | μ₀₂/μ₀₁, μ₂₀μ₀₂/μ₀₁² | 0.6447001840, 0.6447001916 | 0.644700185(5) |
| p_c | S | 0.6447001775 | |

For ν∥, ν⊥ and p_c the 146-term values already sit inside Jensen's error bars. The S, μ₀₁, μ₀₂ and μ₂₀ estimates are still drifting upward toward his values, by about 1–5 × 10⁻⁷ per term at T = 146. Jensen reported the same upward drift.

**Error measure.** For every series the approximant spread at fixed T is smaller than the change between successive T. So the spread understates the error, and the gate uses the drift (change of the central estimate per term) instead.

**Gate result** (provisional: the fits pass through noisy medians). log10(drift per term) was fitted linearly in T over 90–146 and extrapolated as a geometric tail:

| Quantity | Error reduction per 10 terms | Projected gain 171 → 230 terms |
| --- | --- | --- |
| ν∥ (R1) | 1.8× | about 30× |
| 2ν⊥ (R2) | 1.9× | about 40× |
| γ (S) | 1.4× | about 6× |
| γ + 2ν⊥ (μ₂₀) | 1.1× | about 2× |

The plan's criterion was a 3× gain at 230 terms or 2× at 200. It is met comfortably for ν∥, ν⊥, γ and p_c; μ₂₀ alone converges too slowly to matter.

**Verdict: the M2 gate is passed.** Extending the series to about 200–230 terms should sharpen ν∥ and ν⊥ by roughly one order of magnitude beyond the 1999 values.

**Caveats:**
- The extrapolations assume the drift keeps decaying geometrically.
- Our projected remaining error at 171 terms (about 2 × 10⁻⁷ for ν∥) is much smaller than Jensen's quoted ±6 × 10⁻⁶. Either his error bars were conservative or the drift proxy is optimistic; a longer series is what will tell.

**Update with 151 and 156 terms** ([results/analysis/bond156_gate_report.md](results/analysis/bond156_gate_report.md)). The ratio-series estimates have stabilized, and γ and γ + 2ν⊥ keep rising toward Jensen's values:

| Quantity | T = 146 | T = 151 | T = 156 | Jensen 1999 (171 terms) |
| --- | --- | --- | --- | --- |
| ν∥ (R1) | 1.7338449 | 1.7338449 | 1.7338448 (spread 7e-7) | 1.733847(6) |
| 2ν⊥ (R2) | 2.1937084 | 2.1937081 | 2.1937080 (spread 8e-7) | 2.193708(4) |
| γ (S) | 2.2777184 | 2.2777220 | 2.2777224 | 2.277730(5) |
| γ + 2ν⊥ (μ₂₀) | 4.4714038 | 4.4714069 | 4.4714110 | 4.471425(15) |
| x_c (R1 / R2) | 0.6447001840 / …1916 | 0.6447001840 / …1911 | 0.6447001839 / …1908 | 0.644700185(5) |

With the 151- and 156-term points included, the drift fits give a 60× (ν∥) and 40× (2ν⊥) projected gain from 171 to 230 terms, consistent with the 146-term analysis.

**Biased approximants.** Q_K is forced to vanish at x_c (K = 2, L = 0, 2, …, 10, M = 136 … 146; [analysis/biased_scan.py](analysis/biased_scan.py), output [results/analysis/bond146_biased.json](results/analysis/bond146_biased.json)). At Jensen's p_c = 0.644700185 the 146-term series gives:

| Quantity | Biased estimate, 146 terms | Jensen 1999 | Difference |
| --- | --- | --- | --- |
| γ | 2.2777279 ± 0.6e-6 | 2.277730(5) | −2.1e-6 |
| ν∥ | 1.7338458 ± 0.1e-6 | 1.733847(6) | −1.2e-6 |
| 2ν⊥ | 2.1937038 ± 1.1e-6 | 2.193708(4) | −4.2e-6 |
| γ + 2ν⊥ | 4.4714237 ± 3.7e-6 | 4.471425(15) | −1.3e-6 |

The ± values are the spread over approximants. All four agree with Jensen within his error bars. Repeating the scan with the 156-term series ([results/analysis/bond156_biased.json](results/analysis/bond156_biased.json)) gives, at p_c = 0.644700185: γ = 2.2777275, ν∥ = 1.7338459, 2ν⊥ = 2.1937016 and γ + 2ν⊥ = 4.4714237. These are unchanged from 146 terms within 1 × 10⁻⁶ (2ν⊥ within 2.2 × 10⁻⁶), so the biased estimates have converged at this length.

Sensitivity to the assumed critical point is dγ/dp_c ≈ 1.5 × 10³ and dν∥/dp_c ≈ 1.0 × 10³. So Jensen's ±5 × 10⁻⁹ on p_c alone allows ±5–8 × 10⁻⁶ in these exponents. The biased S and μ₀₂/μ₀₁ estimates equal Jensen's γ and ν∥ at x_c = 0.64470018615 and 0.64470018620, inside his p_c interval.


## F6. No small linear ODE (D-finiteness search)

[analysis/dfinite.py](analysis/dfinite.py) solves the linear system for an ODE Σ_{i≤k} P_i(x) θⁱ f = 0 with deg P_i ≤ d modulo two 62-bit primes. It uses 10 more equations than unknowns, and was checked on a known D-finite series (central binomial coefficients, found at order 1, degree 1).

For all four 146-term bond series there is no such ODE whenever (k + 1)(d + 1) ≤ 137, for k = 1 … 10. Examples of excluded sizes:

| Order k | Largest degree d excluded |
| --- | --- |
| 1 | 67 |
| 3 | 33 |
| 6 | 18 |
| 10 | 11 |

This is a weak exclusion. Known D-finite lattice series often need ODEs far larger than this (the Ising χ̃⁽⁵⁾ ODE has order 33). It is reported as a baseline for the haruspicy approach (RESEARCH_PLAN M6), not as evidence of non-D-finiteness. Output: [results/analysis/dfinite_bond146.txt](results/analysis/dfinite_bond146.txt).

## F7. Measured cost and projections for the compute decision (M4)

**Measured** (single thread, one prime per process, all 12 logical cores also busy with another job):

| Run | Binary | Peak memory | Time per prime |
| --- | --- | --- | --- |
| bond, n = 126 | u64, v4 | 210 MiB | 2.8 min |
| bond, n = 146 | u64, v4 | 1.19 GB | 31 min |
| bond, n = 156 | u32, v8 | 1.33 GB | 62–65 min with 4–5 of our processes running at once; 32–41 min with fewer |
| bond, n = 156 | u32, v10/v11 | 1.31 GB | 40 min with 4 of our processes running; 21–22 min with 3 |

**Growth:** states and memory grow by 1.09 per term, time by about 1.10 per term. Since these runs, engine v10 is about 20% faster and 5% leaner, and `--no-x` (dropping μ₂₀) roughly halves memory.

**Projections** (rough; they scale the measured numbers by 1.09–1.10 per term). The bond series needs about 0.96 bits per term, so 7 primes of 31 bits or 4 of 62 bits including a verification prime.

| Target order | Memory per prime (u32, all moments) | Single-thread time per prime, contended | Feasible where |
| --- | --- | --- | --- |
| 171 (reproduce 1999) | about 4.6 GB (about 2.5 GB with `--no-x`) | about 1.5 h with v11 (scaled from 22 min at n = 156) | This PC: about 10 h for 7 primes with all moments in one process, or about 4–5 h with `--no-x` in two processes, plus a separate μ₂₀ run |
| 200 | about 57 GB | about 70 h (much less multithreaded and uncontended) | A 128 GB node with the sharded multithreaded mode (`--threads`), roughly 3 h per prime at 16 threads (estimate) |
| 230 | about 0.8 TB | far beyond single-thread | A 1 TB node, roughly 15–20 h per prime at 32 threads (estimate), so several days for 7 primes |

**Parallel scaling** (measured at 03:29, after the other job had stopped). Bond, n = 120, one prime, u64, block-parallel mode (`--threads T --block 8`). The 6-core / 12-thread laptop was still running four other single-threaded processes of ours.

| Threads | Time | Speed-up | Peak memory |
| --- | --- | --- | --- |
| 1 (streaming) | 51.4 s | 1.0× | 104 MiB |
| 2 | 31.2 s | 1.65× | 146 MiB |
| 4 | 17.4 s | 2.95× | 146 MiB |
| 6 | 14.1 s | 3.65× | 146 MiB |
| 6, `--block 16` | 29.5 s | 1.7× | 145 MiB |

Parallel efficiency is about 75% at 4 threads and 60% at 6 here, limited by the busy physical cores. The parallel mode lacks streaming, so it needs about 40% more memory. The block size matters. At 6 threads, blocks of 2, 4, 6, 8 and 12 took 15.8, 13.9, 14.0, 14.2 and 17.2 s, so 4–8 is best (default 8). In the first measurement, a block of 16 took twice as long as 8. Scaling on a many-core server is still unmeasured; it is the first thing to check before renting one.

**Update, November 24: out of core changes the decision.** `dpenum --spill` streams every layer through disk ([enum/README.md](enum/README.md), commit b28d71a), so memory no longer limits the order on this laptop. Measured with the u32 build, bond, all four moments, one prime and 4 threads, while the order-130 wall run used the other 6:

| Run | Peak working set | Time | Largest layer | Disk traffic |
| --- | --- | --- | --- | --- |
| n = 150, in memory | 700 MiB | 726 s | n/a | n/a |
| n = 150, spilled | 359 MiB | 673 s | n/a | small |
| n = 171, spilled | 509 MiB | 55 min | 2.6 GB on disk | 226 GiB |

All three outputs agree exactly with the stored 171-term series. Streaming through disk is no slower than holding the layer in memory, and memory holds only the shards in flight: about threads × 2 × layer ÷ shards, so `--shards` has to grow with the layer. The binding constraints are now time and disk space. Scaling by 1.09 per term for size and 1.10 per term for time gives these projections:

| Bond order | Layer on disk | Time per prime (4 threads, shared) | Primes (31-bit) | Disk writes per prime |
| --- | --- | --- | --- | --- |
| 190 | about 13 GB | about 6 h | 7 | about 1.4 TB |
| 200 | about 32 GB | about 15 h | 8 | about 3.6 TB |
| 210 | about 75 GB, 150 GB disk | about 38 h | 8 | about 9 TB |

The largest coefficients (μ₀₂) grow by about 0.96 bits per term (164 bits at 171). That is about 193 bits at order 200, so seven 31-bit primes carry them and an eighth verifies. Order 200 therefore fits on the laptop: about 5 days sharing the machine, less on its own. Order 210 is at the limit of the free disk. A large-memory node is no longer needed below about 210 terms; beyond that, a cloud run with the same spill mode needs disk rather than RAM.

## F8. Site series to orders 136 and 146, and the site critical point from universality

[results/series/site136.json](results/series/site136.json) holds the exact site series to order 136 (Jensen 1999 reached 158). It was reconstructed from four 62-bit primes and verified with the fourth; the largest coefficient has 152 bits, and the series matches the M0 ground truth to order 15.

**Unbiased analysis** ([results/analysis/site136_gate_report.md](results/analysis/site136_gate_report.md)). The site series converges more slowly and less regularly than the bond series, as Jensen also found. At T = 136:

| Quantity | This work, T = 136 | Jensen site, T = 158 | Bond value |
| --- | --- | --- | --- |
| x_c | 0.7054851–0.7054853 | 0.70548515(20) | |
| γ | 2.27760 | 2.27765(6) | 2.277730 |
| ν∥ (R1) | 1.73378 | 1.73381(4) | 1.733847 |
| 2ν⊥ (R2) | 2.19378 | 2.19377(5) | 2.193708 |

**Biased analysis.** Following Jensen 1999 §4.2, biased approximants were scanned over x_c and the points found where each biased site exponent equals the bond value. Output: [results/analysis/site136_biased.json](results/analysis/site136_biased.json).

| Series | Bond exponent imposed | Site x_c where it is matched |
| --- | --- | --- |
| S | γ = 2.277730 | 0.70548526 |
| μ₀₂/μ₀₁ | ν∥ = 1.733847 | 0.70548523 |
| μ₂₀μ₀₂/μ₀₁² | 2ν⊥ = 2.193708 | 0.70548516 |
| μ₂₀ | γ + 2ν⊥ = 4.471425 | 0.70548525 |

The mean of the four is 0.70548522 with a spread of about ±4 × 10⁻⁸, matching Jensen's biased estimate p_c(site) = 0.70548522(4) from 158 terms. The two lattices are consistent with a common set of exponents (universality) at this precision.

**Extended to order 146** ([results/series/site146.json](results/series/site146.json)):
- seven 31-bit primes, verified; the largest coefficient has 163 bits; the 136-term series is an exact prefix;
- 17–18 min per prime once the other job had stopped.

Unbiased estimates at 146 terms ([results/analysis/site146_gate_a.json](results/analysis/site146_gate_a.json)) barely moved from 136:

| Quantity | T = 146 |
| --- | --- |
| x_c | 0.7054851–0.7054853 |
| γ | 2.27759–2.27764 |
| ν∥ | 1.73379–1.73380 |
| 2ν⊥ | 2.19376–2.19379 |

Biased crossings at 146 terms ([results/analysis/site146_biased.json](results/analysis/site146_biased.json)):
- μ₀₂/μ₀₁ at 0.70548523 and μ₂₀μ₀₂/μ₀₁² at 0.70548519, both consistent with 0.70548522(4).
- The biased S and μ₂₀ estimates became erratic above x_c ≈ 0.7054852 (spread up to 3 × 10⁻⁴) and did not cross the bond values in the scanned range, so they are not used.

The site series converges slowly. As in 1999, the site critical point is best fixed by imposing the bond exponents.

## F9. Exploratory: zeros of the ring transfer matrix (start of M6, haruspicy)

[analysis/strip_poles.py](analysis/strip_poles.py) computes det(I − T_L(p)) exactly for bond DP on a ring of L sites. It uses states up to rotation and fraction-free elimination over Z[p], then finds all complex zeros with python-flint's rigorous root finder. These zeros are the candidate poles of the ring mean cluster size S_L(p), which is a rational function of p. On rings, S_L agrees with the bulk series through order 2L − 1 (checked for L = 4, 6, 8).

| L | Orbit states | det degree | Zero nearest p_c |
| --- | --- | --- | --- |
| 5 | 7 | 32 | 0.7163 ± 0.5275i |
| 6 | 13 | 58 | 0.6749 ± 0.4064i |
| 7 | 19 | 102 | 0.6577 ± 0.3348i |
| 8 | 35 | 198 | 0.6489 ± 0.2866i |
| 9 | 59 | 362 | 0.6439 ± 0.2516i |
| 10 | 107 | 710 | 0.6408 ± 0.2249i |

**Observations** (exploratory; see the plot [results/analysis/strip_poles.png](results/analysis/strip_poles.png)):
- **Pinching at p_c.** A pair of zeros pinches toward p_c as L grows, in the way Yang–Lee edges do. The effective exponent from successive imaginary parts falls toward 1/ν⊥ ≈ 0.91: it is about 1.1 between L = 8 and 9.
- **Clustering at the bulk non-physical singularities.** Zeros cluster around −0.517 on the negative axis and −0.226 ± 0.440i, the singularities Jensen located in the bulk series. With growing L they fill out bands and arcs rather than isolated points.

**Cancellation.** By the matrix determinant lemma, S_L = det(I − T + n e_sᵀ)/det(I − T) − 1, and the script removes the common factor of numerator and denominator. Nothing cancels for L ≤ 6. The cancelled degree is 6, 22, 65 and 162 for L = 7, 8, 9 and 10, so the true pole counts are 83, 161, 280 and 529. The reduced rational functions reproduce the bulk series through order 2L − 1, and the poles nearest p_c are unchanged. The plot of the true poles is [results/analysis/strip_poles_reduced.png](results/analysis/strip_poles_reduced.png).

**What this does not show.**
- It does not lead to a non-D-finiteness proof. Even if these poles were shown to accumulate densely as L → ∞, nothing would follow for S(p): ring functions approximate S and are not its coefficients (F23, F36).

L = 10 took about ten minutes. An attempt at L = 11 (187 orbit states) was stopped after 3.2 CPU-hours and 2.8 GB without finishing even the first determinant: Python-level Bareiss elimination on polynomial matrices does not scale past L ≈ 10. Going to L ≈ 14–16 for M6 will need determinants computed modulo primes at many evaluation points in compiled code (for example inside the Rust engine), followed by interpolation and CRT.

## F10. Bond S, μ₀₁, μ₀₂ to order 166

[results/series/bond166.json](results/series/bond166.json) holds the exact S, μ₀₁ and μ₀₂ series to order 166. It was computed with `--no-x`, so μ₂₀ is not included (μ₂₀ remains at order 156).
- Reconstructed from six 31-bit primes and verified with a seventh, 15-bit prime from the u16 build. Mixed prime sizes work because the reconstruction is by the Chinese remainder theorem.
- The largest coefficient has 159 bits.
- The 156-term series is an exact prefix.
- Each prime took about 37–41 min (u32 and u16, three processes at once, `mixlab` busy).

Estimates (full table: [results/analysis/bond166_gate_report.md](results/analysis/bond166_gate_report.md); biased: [results/analysis/bond166_biased.json](results/analysis/bond166_biased.json)):

| Quantity | T = 156 | T = 161 | T = 166 | Jensen 1999 (171) |
| --- | --- | --- | --- | --- |
| γ (S, unbiased) | 2.2777224 | 2.2777244 | 2.2777279 | 2.277730(5) |
| x_c (S, unbiased) | 0.6447001808 | 0.6447001824 | 0.6447001839 | 0.644700185(5) |
| ν∥ (R1, unbiased) | 1.7338448 | 1.7338450 | 1.7338462 | 1.733847(6) |
| x_c (R1, unbiased) | 0.6447001839 | 0.6447001841 | 0.6447001852 | 0.644700185(5) |
| γ (biased at p_c = 0.644700185) | 2.2777275 | | 2.2777278 | 2.277730(5) |
| ν∥ (biased at p_c = 0.644700185) | 1.7338459 | | 1.7338459 | 1.733847(6) |

**Reading.**
- At 166 terms the unbiased critical point from μ₀₂/μ₀₁ is 0.6447001852, Jensen's central value.
- The unbiased γ and ν∥ estimates are within 2.1 × 10⁻⁶ and 0.8 × 10⁻⁶ of his.
- The biased estimates at his p_c have not changed by more than 3 × 10⁻⁷ between 146 and 166 terms.

These numbers come from an independently written program, and they are consistent with Jensen's 1999 series and analysis.

## F11. Bond S, μ₀₁, μ₀₂ at Jensen's own length, 171 terms

[results/series/bond171.json](results/series/bond171.json) holds the exact S, μ₀₁ and μ₀₂ series to order 171, the length of Jensen's 1999 bond series. μ₂₀ is not included (`--no-x`).
- Reconstructed from seven 31-bit primes and verified; the largest coefficient has 164 bits; the 166-term series is an exact prefix.
- The analysis below ran on the 6-prime reconstruction while the 7th prime was computing. That reconstruction proved identical to the verified series.

**Cost.** One process with 6 threads in block-parallel mode (`--threads 6 --block 6`, u32, `--no-x`) took 11.0–12.1 min per prime, about 80 min for all seven, with a 2.2 GB peak. This was on the laptop after the other job had stopped.

**Estimates at equal length** ([results/analysis/bond171_gate_report.md](results/analysis/bond171_gate_report.md), [results/analysis/bond171_biased.json](results/analysis/bond171_biased.json)):

| Quantity | This work, 171 terms | Jensen 1999, 171 terms | Difference |
| --- | --- | --- | --- |
| p_c from μ₀₂/μ₀₁ (unbiased) | 0.6447001855 | 0.644700185(5) | +5e-10 |
| p_c from S (unbiased) | 0.6447001847 | | −3e-10 |
| ν∥ (μ₀₂/μ₀₁, unbiased) | 1.7338467 | 1.733847(6) | −3.5e-7 |
| γ (S, unbiased) | 2.2777288 | 2.277730(5) | −1.2e-6 |
| γ + ν∥ (μ₀₁) | 4.0115503 | 4.01156(1) | −9.7e-6 |
| γ + 2ν∥ (μ₀₂) | 5.7453796 | 5.74539(1) | −1.0e-5 |
| γ (biased at 0.644700185) | 2.2777276 | 2.277730(5) | −2.4e-6 |
| ν∥ (biased at 0.644700185) | 1.7338459 | 1.733847(6) | −1.1e-6 |

**Conclusions.**
- Every estimate agrees with Jensen's within his quoted error, from series computed by an independently written program and analysed with an independently written approximant code. This is the strongest available evidence, short of comparing his coefficient files, that the two series are the same and that his 1999 numbers are sound.
- The biased estimates are identical to the 146-, 156- and 166-term values within about 3 × 10⁻⁷, so at fixed p_c the limiting uncertainty is p_c itself.
- dν∥/dp_c ≈ 1.0 × 10³, so pinning p_c to ±1 × 10⁻¹⁰ would fix ν∥ to about ±1 × 10⁻⁷. That is the case for the longer series in M5.

## F12. All four bond moment series at 171 terms: μ₂₀ completes Jensen's 1999 set

[results/series/bond171.json](results/series/bond171.json) now holds μ₂₀ to order 171, alongside the verified S, μ₀₁ and μ₀₂ (F11). This completes the set of series Jensen 1999 analysed.

**Verification.**
- μ₂₀ was reconstructed from twelve 15-bit primes ([analysis/combine_bond171_mu20.py](analysis/combine_bond171_mu20.py)).
- Its largest coefficient has 157 bits; eleven primes give 165 bits, and the twelfth prime changes nothing (leave-last-out check).
- The order-156 μ₂₀ series is an exact prefix.
- Every one of the twelve runs also recomputed S, μ₀₁ and μ₀₂ and reproduced the 171-term series of F11 modulo its prime. That makes twelve independent checks of the earlier result, by a different build (u16 against u32) with different moment storage (all three moments against `--no-x`).

**Engine change (v14).** Parallel blocks now split the old layer into per-target pieces and free each piece once it has been stepped. Previously the whole old layer and the whole new layer were held at the same time. Freed heap memory is returned to Windows after each block. Output is identical.

Peak working set, order 150, all moments, u16, 6 threads, measured with [analysis/peakmem.ps1](analysis/peakmem.ps1):

| Engine | Peak working set | Time |
| --- | --- | --- |
| v13 | 694 MiB | 272 s |
| v14 | 486–491 MiB | 235–256 s |

**Cost at order 171** (all moments, u16, `--threads 6 --block 6`, with another job using all 12 logical cores):
- 22–24 min per prime, 4.5 h for twelve;
- heap peak 1.80 GB and peak working set 2.1 GB, against about 4.4 GB projected in F7 for the 31-bit build with the old engine.

**Estimates** ([results/analysis/bond171_gate_report.md](results/analysis/bond171_gate_report.md), [results/analysis/bond171_biased_x.json](results/analysis/bond171_biased_x.json)):

| Quantity | 156 terms | 171 terms | Jensen 1999 |
| --- | --- | --- | --- |
| 2ν⊥ (μ₂₀μ₀₂/μ₀₁², unbiased) | 2.1937080 | 2.1937077 (spread 3e-7) | 2.193708(4) |
| p_c from μ₂₀μ₀₂/μ₀₁² (unbiased) | 0.6447001908 | 0.6447001905 | 0.644700185(5) |
| γ + 2ν⊥ (μ₂₀, unbiased) | 4.4714110 | 4.4714139 | 4.471425(15) |
| γ + 2ν⊥ (biased at 0.644700185) | 4.4714237 | 4.4714267 | |
| 2ν⊥ (biased at 0.644700185) | 2.1937016 | 2.1936998 | |

**Drift.** The unbiased 2ν⊥ estimate drifts by only about 2 × 10⁻⁸ per term from 156 to 171 terms. With the 161–171-term points included, the drift fit gives an error factor of 1.9× per 10 terms. The fit projects a 40× gain from 171 to 230 terms, unchanged from F5. γ + 2ν⊥ from μ₂₀ is still creeping up by about 1 × 10⁻⁷ per term, as Jensen also found.

**One tension, inside Jensen's error bars.** The μ₂₀μ₀₂/μ₀₁² ratio puts the critical point at 0.6447001905, about 5 × 10⁻⁹ above the p_c from S and μ₀₂/μ₀₁ (0.6447001847–0.6447001855). That is at the upper edge of Jensen's 0.644700185(5).
- The 2ν⊥ estimate is steep in the assumed p_c: about 1.9 × 10⁻⁵ per 10⁻⁸.
- Biased at Jensen's central p_c, 2ν⊥ = 2.1936998, 2.0 of his error bars low.
- Unbiased, 2ν⊥ = 2.1937077, in agreement with his value.
- So the 2ν⊥ value depends on which critical point it is paired with. Jensen's quoted 2ν⊥ evidently used the series' own critical point.
- Consistency check: biased at 0.644700185, (γ + 2ν⊥) − γ = 4.4714267 − 2.2777276 = 2.1936991, which matches the biased R2 value. So the two routes agree once the same p_c is used.
- The 5 × 10⁻⁹ gap between the two series' critical points is the most useful target for longer series: shrinking it pins p_c and both ν's together.

**Conclusion.** All four 1999 series are reproduced at full length, and every unbiased estimate agrees with Jensen's within his quoted errors. That finishes the reproduction goal for the bond lattice (plan goal 1). The site series was completed to 158 next (F13).

## F13. Site series at Jensen's own length, 158 terms

[results/series/site158.json](results/series/site158.json) holds all four site series (S, μ₀₁, μ₀₂, μ₂₀) to order 158, the length of Jensen's 1999 site series.

**Verification.**
- Fourteen 15-bit primes (u16 build, [analysis/site158_queue.sh](analysis/site158_queue.sh)) give a product above 2²¹⁰; the largest coefficient has 177 bits.
- The leave-last-out check passes (crt.py).
- All four order-146 site series (F8), computed with 31-bit primes by the older engine, are exact prefixes.

**Cost** (all moments, `--threads 6 --block 6`):
- Heap peak 1.34 GB per prime, the same for every prime.
- 390–400 s per prime with the machine otherwise idle, and 800–890 s while the other job was running.
- 1 h 48 min for all fourteen primes.

**Unbiased estimates** ([results/analysis/site158_gate_report.md](results/analysis/site158_gate_report.md), K = 2 and 3, same settings as the bond analysis):

| Quantity | This work, T = 146 | This work, T = 158 | Jensen site, T = 158 | Bond value (J99) |
| --- | --- | --- | --- | --- |
| x_c (S, μ₀₂/μ₀₁) | 0.7054851–0.7054853 | 0.7054851–0.7054852 | 0.70548515(20) | |
| γ (S) | 2.27762 | 2.27758–2.27765 | 2.27765(6) | 2.277730 |
| ν∥ (μ₀₂/μ₀₁) | 1.73380 | 1.73380–1.73382 | 1.73381(4) | 1.733847 |
| 2ν⊥ (μ₂₀μ₀₂/μ₀₁²) | 2.19377 | 2.19376–2.19378 | 2.19377(5) | 2.193708 |
| γ + 2ν⊥ (μ₂₀) | 4.47124 | 4.47124–4.47130 | | 4.471425 |

Every site estimate agrees with Jensen's 158-term site values. The site exponents are still visibly drifting toward the bond values, as he noted. Measured from the bond values at 158 terms:
- γ is 1.2 × 10⁻⁴ low and has nearly stopped moving;
- ν∥ is 3.7 × 10⁻⁵ low and closes by about 1.3 × 10⁻⁶ per term;
- 2ν⊥ is 6.1 × 10⁻⁵ high and closes by about 4 × 10⁻⁷ per term.

The drift fits give error factors of 1.4× (ν∥) and 1.6× (2ν⊥) per 10 terms, against 1.9× for bond 2ν⊥ (F12). The site lattice is the slower route to the exponents.

**The site critical point from universality** ([results/analysis/site158_biased.json](results/analysis/site158_biased.json)): biased approximants, scanning x_c and locating where each site exponent equals the bond value:

| Series | Bond exponent imposed | 136 terms | 146 terms | 158 terms |
| --- | --- | --- | --- | --- |
| μ₀₂/μ₀₁ | ν∥ = 1.733847 | 0.70548523 | 0.70548523 | 0.70548523 |
| μ₂₀μ₀₂/μ₀₁² | 2ν⊥ = 2.193708 | 0.70548516 | 0.70548519 | 0.70548520 |

- Mean at 158 terms: 0.70548521 with a half-spread of 1.5 × 10⁻⁸. Jensen's biased estimate is p_c(site) = 0.70548522(4).
- As at 146 terms, the biased S and μ₂₀ exponents peak just below the bond values (2.277715 and 4.471385, both near x_c = 0.7054852–0.7054853) and do not cross them, so they are not used.

**Same pattern as bond.** The unbiased critical point from μ₂₀μ₀₂/μ₀₁² (0.70548526) sits above the ones from S and μ₀₂/μ₀₁ (0.70548515–0.70548518), the same ordering as the 5 × 10⁻⁹ gap on the bond lattice (F12), but about 20× wider here.

**Conclusion.** Both of Jensen's 1999 series sets are now reproduced at full length (bond 171, site 158), with every estimate inside his quoted errors. Plan goal 1 (an independent, public reproduction) is complete. The series files are in [results/series/](results/series/).

## F14. A direct wall series for the mean cluster length: τ₁ = 1.00010(2), not 1

**Question.** Next to an impenetrable wall, the mean cluster length T = Σ_t P(t) diverges as (p_c − p)^−τ₁. Jensen (1999 II) did not have a series for T. He derived τ₁ = γ₁ − (γ + ν⊥ − ν∥)/2 = 1.00014(2) from his 173-term γ₁ = 1.82051(1) and the bulk exponents, called it "tantalizingly close" to the conjecture τ₁ = 1, and asked for a direct series. This finding supplies one.

**Engine.** `dpwall` ([enum/src/wall.rs](enum/src/wall.rs), described in [enum/README.md](enum/README.md#dpwall-the-wall-series)) is a path-union transfer matrix that keeps every row state. P(t) is the inclusion–exclusion sum over row-t states, (−1)^(k−1) times the weight of a state with k wet sites. The same sweep gives S and the t and x moments Σ t^k C and Σ x^k C (k = 1, 2).

**Verification.**
- An independent Python checker ([analysis/wall_ground_truth.py](analysis/wall_ground_truth.py)) computes the series two ways, by the exact Domany–Kinzel transfer matrix and by the path-union expansion. Both agree to order 30, and the engine reproduces them.
- [results/series/wall110.json](results/series/wall110.json): order 110 from three 62-bit primes ([analysis/wall110_queue.sh](analysis/wall110_queue.sh)). The largest coefficient has 106 bits, and the leave-last-out check passes. The order-67 run ([results/series/wall67.json](results/series/wall67.json)) is an exact prefix.
- Every entry of Table 1 of Essam, Guttmann, Jensen and TanlaKishani (1996) matches, rows 0–67, all six series ([analysis/egjt96_wall_table.txt](analysis/egjt96_wall_table.txt), [analysis/check_wall_table.py](analysis/check_wall_table.py)).
- That table computed columns directly only to t = 49. Its T coefficients of order 50 and above also rested on a conjectured closed form for the leading column differences (their Eq. 14) and fitted corrections (Eq. 15). The direct computation confirms all of them to order 67, so the conjecture holds that far.

**Cost.** 37 min per prime on the idle machine. Peak 28.3 M states and 2.2 GB. Total wall clock 6 h 51 min, including a pause and time shared with another job. States grow about 1.14× per order, so order 120 would need about 8 GB, which is out of reach without the memory work in M3. (Done after that work: see F15.)

**Biased estimates** ([results/analysis/wall110_biased.json](results/analysis/wall110_biased.json)): differential approximants with p_c fixed at Jensen's bulk value 0.644700185, L = 0, 3, 6, 9, and M = T−10 … T in steps of 2. Each entry is the median over approximants; the half-spread at 110 terms is 1–3 × 10⁻⁵.

| Terms | τ₁ (T), K = 2 | τ₁ (T), K = 3 | γ₁ (S), K = 2 | γ₁ (S), K = 3 | ν∥ (Σt²C/ΣtC), K = 3 | ν⊥ (Σx²C/ΣxC), K = 3 |
| --- | --- | --- | --- | --- | --- | --- |
| 67 | 1.000308 | 1.000128 | 1.820752 | 1.820755 | 1.733792 | 1.096849 |
| 80 | 1.000276 | 1.000117 | 1.820573 | 1.820779 | 1.733762 | 1.096807 |
| 90 | 1.000191 | 1.000102 | 1.820610 | 1.820605 | 1.733814 | 1.096803 |
| 100 | 1.000102 | 1.000097 | 1.820584 | 1.820553 | 1.733825 | 1.096874 |
| 110 | 1.000103 | 1.000106 | 1.820569 | 1.820546 | 1.733839 | 1.096841 |
| Jensen 1999 II | | | 1.82051(1) | 1.82051(1) | bulk 1.733847(6) | bulk 1.096854(4) |

- **Robustness** ([results/analysis/wall110_biased_robust.json](results/analysis/wall110_biased_robust.json)): with L = 0–12 in steps of 2 and K = 2, 3, 4, every τ₁ median at 100, 105 and 110 terms lies in 1.000096–1.000109. First-order approximants (K = 1) give 1.00022; they are the least reliable and are not used.
- **Critical point.** Moving p_c by ±5 × 10⁻⁹ (Jensen's error) moves τ₁ by ±3 × 10⁻⁶.
- **Sanity check.** The wall ratios recover the bulk ν∥ and ν⊥ to about 1 × 10⁻⁵, as universality requires, and they are still moving toward them.

**Unbiased estimates** ([results/analysis/wall110_unbiased.json](results/analysis/wall110_unbiased.json)) are much weaker for T:
- At 110 terms, K = 3 gives x_c = 0.64470004 and τ₁ = 1.00002 ± 1.1 × 10⁻⁴. K = 2 gives x_c ≈ 0.6447008 from only 14 approximants.
- The coefficients of T and S oscillate irregularly in sign. Their ratios point to complex unphysical singularities nearer the origin than p_c (|x| ≈ 0.5), as in the bulk series (F9).
- So the unbiased estimates cannot separate 1 from 1.0001. The biased ones carry the result.

**Verdict.**
- The direct series gives **τ₁ = 1.00010(2)**. The ±2 × 10⁻⁵ covers the K = 2–4 range at 100–110 terms plus the K = 3 drift over the last 43 terms (2 × 10⁻⁵).
- Reaching τ₁ = 1 would need a further downward drift of 1 × 10⁻⁴, about five times what the K = 3 estimates moved between 67 and 110 terms, after they have been flat since 90 terms.
- This is not a proof: a confluent correction with a very small exponent could still bend the estimates. But the conjecture τ₁ = 1 is strongly disfavoured.

**Against the scaling relation.**
- Through τ₁ = γ₁ − (γ + ν⊥ − ν∥)/2 = γ₁ − 0.820369, the direct value implies γ₁ = 1.82047(2).
- Our own biased γ₁ is 1.82054(1) at 110 terms and still falling, by 2 × 10⁻⁴ since 67 terms. Jensen's 173-term value is 1.82051(1).
- The direct estimate τ₁ = 1.00010(2) and Jensen's scaling-relation value 1.00014(2) differ by 1.4 combined σ. The gap is about the size of the remaining drift in the S estimates, which converge more slowly than T.
- So the two routes agree that τ₁ is just above 1. The direct route, converging faster, puts it slightly lower than the scaling route does.

## F15. Wall series to 120 terms: τ₁ = 1.00012(3), still not 1

**Question.** Does the F14 estimate τ₁ = 1.00010(2) hold with 10 more terms?

**Series.** [results/series/wall120.json](results/series/wall120.json): order 120 from five 31-bit primes ([analysis/wall120_queue.sh](analysis/wall120_queue.sh)). The largest coefficient has 116 bits, and the fifth prime verifies the combination. The order-110 series of F14 is an exact prefix of all six series.

**Cost.** The memory work in M3 (u64 keys, no per-state offsets, 31-bit residues; [enum/README.md](enum/README.md#dpwall-the-wall-series)) brought order 120 within reach of this laptop. Peak 98.9 M states and 3.8 GB of tables. About 60 min per prime with 6 threads, and 83 min for the first prime, which shared the machine with other runs. Total 5 h 22 min. Beyond order 121 the engine can now spill layers to disk (`--spill`).

**Analysis** ([analysis/wall120_analysis.sh](analysis/wall120_analysis.sh), 18 min). These are the same three analyses as F14, at 110, 115 and 120 terms. The 110-term rows reproduce F14 exactly.

Biased estimates at p_c = 0.644700185 ([results/analysis/wall120_biased.json](results/analysis/wall120_biased.json), [results/analysis/wall120_biased_robust.json](results/analysis/wall120_biased_robust.json)). These are medians over approximants. K = 2 and 3 use L = 0, 3, 6, 9; K = 4 uses L = 0–12 in steps of 2.

| Terms | τ₁, K = 2 | τ₁, K = 3 | τ₁, K = 4 | γ₁, K = 2 | γ₁, K = 3 | γ₁, K = 4 | ν∥, K = 3 | ν⊥, K = 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 1.000103 | 1.000106 | 1.000096 | 1.820569 | 1.820546 | 1.820538 | 1.733839 | 1.096841 |
| 115 | 1.000126 | 1.000114 | 1.000095 | 1.820563 | 1.820542 | 1.820535 | 1.733840 | 1.096838 |
| 120 | 1.000141 | 1.000116 | 1.000098 | 1.820560 | 1.820536 | 1.820536 | 1.733840 | 1.096841 |

- **Spread.** Half-spreads at 120 terms are 4 × 10⁻⁶ for K = 3 and 4–5 × 10⁻⁵ for K = 2 and K = 4.
- **Drift.** K = 3 had fallen from 67 to 100 terms. It has turned up since then, by 1 × 10⁻⁵ over the last 10 terms. K = 2 rose by 4 × 10⁻⁵, and K = 4 stayed flat. So the different K no longer agree as closely as they did at 110 terms. The upward turn means F14's error bar was too small.
- **Critical point.** Moving p_c by ±5 × 10⁻⁹ moves τ₁ by ±3 × 10⁻⁶, as in F14.
- **Sanity check.** The wall ratios still give the bulk ν∥ and ν⊥ to within 1 × 10⁻⁵.

**Unbiased estimates** ([results/analysis/wall120_unbiased.json](results/analysis/wall120_unbiased.json)). At 120 terms, K = 3 gives x_c = 0.64470007 and τ₁ = 1.00006 ± 7 × 10⁻⁵. K = 2 gives x_c = 0.6447001 and τ₁ = 1.00011 ± 2.1 × 10⁻⁴. These are tighter than at 110 terms, but they still cannot separate 1 from 1.0001.

**Verdict.**
- **τ₁ = 1.00012(3).** This covers K = 2–4 at 120 terms: 1.000098 to 1.000141.
- Every biased estimate lies at least 9.5 × 10⁻⁵ above 1, and none of them is moving toward 1. So the conjecture τ₁ = 1 remains strongly disfavoured, with the same caveat as F14 about a confluent correction with a very small exponent.
- The direct value now agrees with Jensen's scaling-relation value 1.00014(2): the two differ by 0.6 combined σ, down from 1.4σ in F14. K = 2 at 120 terms gives his value exactly.
- Through the scaling relation, τ₁ = 1.00012(3) implies γ₁ = 1.82049(3). Jensen's 1.82051(1) lies inside that range. Our own biased γ₁ is 1.82054(2) and still falling by about 1 × 10⁻⁵ per 10 terms.

## F16. Wall series to 130 terms: τ₁ = 1.00012(1)

**Question.** F15 found the K = 2, 3 and 4 estimates of τ₁ drifting apart at 120 terms. Do they settle with 10 more terms?

**Series.** [results/series/wall130.json](results/series/wall130.json): order 130 from six 31-bit primes with u128 keys ([analysis/wall130_queue.sh](analysis/wall130_queue.sh)). The largest coefficient has 126 bits, and the sixth prime verifies the combination. The order-110 and order-120 series are exact prefixes of all six series.

**Cost.** Peak 339 M states. The largest layer, 15.8 GB, lives on disk (`--spill`); each prime moves 2.3 TB through it. With 6 threads on the old laptop a prime took 3.2–4.0 h. On the new machine (Ryzen 9 9900X, 12 threads) it took 1.8–2.2 h, while sharing the machine with bond200 at the end. The run spanned November 24–26 with several pauses and a move between machines, resuming from checkpoints each time.

**Analysis** ([analysis/wall130_analysis.sh](analysis/wall130_analysis.sh), 15 min). These are the same three analyses as F15, at 120, 125 and 130 terms. The 120-term rows reproduce F15 exactly.

Biased estimates at p_c = 0.644700185 ([results/analysis/wall130_biased.json](results/analysis/wall130_biased.json), [results/analysis/wall130_biased_robust.json](results/analysis/wall130_biased_robust.json)), with the same approximant sets as F15:

| Terms | τ₁, K = 2 | τ₁, K = 3 | τ₁, K = 4 | γ₁, K = 2 | γ₁, K = 3 | γ₁, K = 4 | ν∥, K = 3 | ν⊥, K = 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 120 | 1.000141 | 1.000116 | 1.000098 | 1.820560 | 1.820536 | 1.820536 | 1.733840 | 1.096841 |
| 125 | 1.000146 | 1.000116 | 1.000118 | 1.820560 | 1.820525 | 1.820534 | 1.733840 | 1.096841 |
| 130 | 1.000124 | 1.000118 | 1.000120 | 1.820545 | 1.820525 | 1.820520 | 1.733840 | 1.096841 |

- **Convergence.** At 130 terms K = 2, 3 and 4 lie within 6 × 10⁻⁶ of each other (1.000118–1.000124), against 4.3 × 10⁻⁵ at 120 terms. K = 4 rose by 2.2 × 10⁻⁵ to meet K = 3, and K = 2 fell by 1.7 × 10⁻⁵. Even the first-order approximants (K = 1), unused before, now give 1.000119.
- **Spread.** Half-spreads at 130 terms are 2.4 × 10⁻⁶ for K = 3, 1.7 × 10⁻⁵ for K = 4 and 5.8 × 10⁻⁵ for K = 2.
- **Drift.** K = 3 has moved by only 2 × 10⁻⁶ since 120 terms.
- **Critical point.** Moving p_c by ±5 × 10⁻⁹ moves τ₁ by ±3 × 10⁻⁶, as before.
- **Sanity check.** The wall ratios give ν∥ = 1.733840 and ν⊥ = 1.096841, unchanged since 120 terms. They are 7 × 10⁻⁶ and 1.3 × 10⁻⁵ below the bulk values.

**Unbiased estimates** ([results/analysis/wall130_unbiased.json](results/analysis/wall130_unbiased.json)). K = 3 is moving toward the biased result: x_c = 0.64470007, 0.64470010 and 0.64470014 at 120, 125 and 130 terms, with τ₁ = 1.00006, 1.00007 and 1.00009 ± 4 × 10⁻⁵. At 130 terms it puts τ₁ = 1 more than two spreads away for the first time. K = 2 gives x_c = 0.6447004, too high, and τ₁ = 1.00024 ± 6 × 10⁻⁵.

**Verdict.**
- **τ₁ = 1.00012(1).** The ±1 × 10⁻⁵ covers K = 2–4 at 130 terms, the p_c uncertainty and the recent K = 3 drift, with room for the slower K = 2 and K = 4 movement.
- The F15 drift has resolved: the approximant orders now agree, and no estimate moves toward 1. The conjecture τ₁ = 1 sits 12 error bars away. The same caveat about a confluent correction with a very small exponent applies.
- Jensen's scaling-relation value 1.00014(2) differs by 0.9 combined σ.
- Through the scaling relation, τ₁ = 1.00012(1) implies γ₁ = 1.82049(1), and Jensen's 1.82051(1) is 1.4σ away. Our own biased γ₁ has fallen to 1.82053(2) and is still moving down by about 1 × 10⁻⁵ per 10 terms, toward both values.

## F17. Bond series to 200 terms: the first extension past Jensen's 171

**Question.** Do 29 more bond terms sharpen p_c and the bulk exponents as the gate (F5, F12) projected, and does the 5 × 10⁻⁹ gap between the μ₂₀μ₀₂/μ₀₁² critical point and the others (F12) close?

**Series.** [results/series/bond200.json](results/series/bond200.json): S, μ₀₁, μ₀₂ and μ₂₀ to order 200 from eight 31-bit primes ([analysis/bond200_queue.sh](analysis/bond200_queue.sh)). The largest coefficient (μ₀₂) has 192 bits, as projected in F7; seven primes carry it and the eighth verifies the combination. The 166- and 171-term series, including μ₂₀, are exact prefixes.

**Cost.** Out of core (`--spill`, 768 shards), u32. Peak 161 M states; the largest layer, 25.9 GB, lives on disk, and each prime moves about 2.5 TB through it with a 1.6 GB heap peak. The first prime started on the old laptop at 6 threads; the rest ran on the new machine (Ryzen 9 9900X, 12 threads) at 70–90 min per prime, against the 15 h per prime projected for the laptop in F7. The last prime was resumed from a v17 checkpoint by v18 (narrow spill keys) and passed the CRT check.

**Analysis** ([analysis/bond200_analysis.sh](analysis/bond200_analysis.sh), 15 min with one process per length). The same unbiased gate as F11/F12 (K = 2 and 3, L = 0–10, all six series) at 161, 166, …, 196 and 200 terms, all run on the 200-term series with today's settings, so every row is comparable. Full table and drift fits: [results/analysis/bond200_gate_report.md](results/analysis/bond200_gate_report.md). The 161–171-term rows reproduce F11/F12 within about 1 × 10⁻⁷ for S, R1 and R2.

Unbiased estimates (K = 2 and 3 pooled):

| Quantity | 171 terms | 186 terms | 200 terms | Jensen 1999 |
| --- | --- | --- | --- | --- |
| γ (S) | 2.2777290 | 2.2777282 | 2.2777295 | 2.277730(5) |
| x_c (S) | 0.6447001848 | 0.6447001843 | 0.6447001848 | 0.644700185(5) |
| ν∥ (R1 = μ₀₂/μ₀₁) | 1.7338468 | 1.7338475 | 1.7338481 | 1.733847(6) |
| x_c (R1) | 0.6447001857 | 0.6447001864 | 0.6447001868 | |
| 2ν⊥ (R2 = μ₂₀μ₀₂/μ₀₁²) | 2.1937077 | 2.1937076 | 2.1937067 | 2.193708(4) |
| x_c (R2) | 0.6447001905 | 0.6447001907 | 0.6447001897 | |
| γ + 2ν⊥ (μ₂₀) | 4.4714111 | 4.4714242 | 4.4714268 | 4.471425(15) |
| x_c (μ₂₀) | 0.6447001798 | 0.6447001842 | 0.6447001851 | |
| γ + ν∥ (μ₀₁) | 4.0115549 | 4.0115580 | 4.0115602 | 4.01156(1) |
| γ + 2ν∥ (μ₀₂) | 5.7453790 | 5.7453842 | 5.7453862 | 5.74539(1) |

- **Agreement.** Every estimate still agrees with Jensen's. γ + ν∥ and γ + 2ν∥, which sat 1 × 10⁻⁵ low at 171 terms, have moved up to within 2 × 10⁻⁷ and 4 × 10⁻⁶ of his values.
- **Critical points converge.** The spread of x_c over S, R1, R2 and μ₂₀ fell from 10.7 × 10⁻⁹ at 171 terms to 4.9 × 10⁻⁹ at 200. μ₂₀ moved up by 5 × 10⁻⁹ to join S; R2 came down by 8 × 10⁻¹⁰, and its gap to R1 shrank from 4.8 to 2.9 × 10⁻⁹. μ₀₁ and μ₀₂ (0.6447001823 and 0.6447001792) are still rising toward the rest.
- **Drift.** On the consistent rows the drift fit now decays for S (1.7× per 10 terms), R1 (1.6×), μ₀₁ (2.3×) and μ₀₂ (2.6×). For R2 and μ₂₀ it does not: R2 has started to drift down (1.3 × 10⁻⁷ per term at 200 terms) as its x_c falls, and μ₂₀ jumped between 181 and 186 terms, where its approximant count dropped to 33. So the "one more digit by 230 terms" projection holds for S, ν∥ and the μ₀ₖ series, but not yet for ν⊥.
- **Stability.** Over 176–200 terms the unbiased γ varies within 1.3 × 10⁻⁶ and ν∥ within 6 × 10⁻⁷, both at about their own spreads.

Biased estimates ([results/analysis/bond200_biased.json](results/analysis/bond200_biased.json), [results/analysis/bond200_biased_x.json](results/analysis/bond200_biased_x.json); K = 2, all 200 terms):

| Quantity | p_c = 0.64470018 | 0.644700185 | 0.64470019 | p_c where it equals Jensen's value | Same, 171 terms |
| --- | --- | --- | --- | --- | --- |
| γ (S) | 2.2777120 | 2.2777325 | 2.2777370 | 0.6447001844 | 0.6447001858 |
| ν∥ (R1) | 1.7338391 | 1.7338456 | 1.7338529 | 0.6447001860 | 0.6447001860 |
| γ + 2ν⊥ (μ₂₀) | 4.4714164 | 4.4714263 | 4.4714466 | 0.6447001843 | 0.6447001844 |
| 2ν⊥ (R2) | 2.1936617 | 2.1936934 | 2.1937071 | | |

- The biased S medians became noisy at 200 terms (half-spread 2 × 10⁻⁵ at 0.644700185, against 5 × 10⁻⁷ at 171), so the S crossing is the weakest. The R1 and μ₂₀ crossings are unchanged from 171 terms to 2 × 10⁻¹⁰.
- Consistency check as in F12: at 0.644700185, (γ + 2ν⊥) − γ = 4.4714263 − 2.2777325 = 2.1936938, against the biased R2 value 2.1936934.
- Biased at Jensen's p_c, 2ν⊥ fell from 2.1936998 to 2.1936934, now 3.6 of his error bars below his 2.193708(4) (1.8 if the error is twice that of his ν⊥ = 1.096854(4); see F21). The steep dependence of 2ν⊥ on p_c (about 2 × 10⁻⁵ per 10⁻⁸) is unchanged, so ν⊥ is still limited by p_c.

**Verdict.**
- **p_c = 0.644700186(4).** This covers the unbiased S, R1, μ₂₀ and R2 critical points at 200 terms (0.6447001848–0.6447001897) and the biased crossings (0.6447001843–0.6447001860). It agrees with Jensen's 0.644700185(5); the improvement is modest, because R2 still sits high and μ₀₁ and μ₀₂ low.
- **γ = 2.27773(1) and ν∥ = 1.733848(6).** The errors are the p_c window propagated through dγ/dp_c ≈ 2.5 × 10³ and dν∥/dp_c ≈ 1.4 × 10³ (from the biased scans); the approximant spreads are much smaller. Both agree with Jensen; neither is yet more precise.
- **2ν⊥ = 2.19369(2).** Over the p_c window the biased R2 ranges from about 2.19367 to 2.193707; the unbiased 2.1937067 is at the top. Jensen's 2.193708(4) is consistent, but the R2 estimate is the one still moving.
- The extension's main gain so far is that the critical points of the different series have halved their spread, and that the μ₀ₖ exponents have converged onto Jensen's values. Pinning p_c below 10⁻⁹, which is what would turn this into an extra digit for every exponent, needs R2 and μ₂₀ to settle; that is the case for 210–230 terms.

## F18. Bond series to 220 terms, and the non-physical singularities built in

**Question.** F17 left R2 (μ₂₀μ₀₂/μ₀₁²) and μ₂₀ unsettled, and with them p_c and ν⊥. Do 20 more terms settle them? Does building in the non-physical singularities near |x| = 0.49, which set the radius of convergence (REVIEW 10.2), sharpen R2?

**Series.** [results/series/bond220.json](results/series/bond220.json): S, μ₀₁, μ₀₂ and μ₂₀ to order 220 from nine 31-bit primes ([analysis/bond220_queue.sh](analysis/bond220_queue.sh)). The largest coefficient (μ₀₂) has 211 bits, as projected from 0.93 bits per term. Eight primes carry it and the ninth verifies. The 200-term series is an exact prefix of all four.

**Cost.** Out of core with `--block 16` and 2048 shards. Block 16 was chosen by a trial at n = 185 ([analysis/block_trial.sh](analysis/block_trial.sh); same prime, identical residues): 1108 s against 1349 s for block 8, with 400 against 714 GiB of disk traffic, but a heap of 1630 against 667 MiB. Peak 688 M states; the largest layer, 105 GB, lives on disk. Each prime moved 7.2 TB through it with a 3.7 GB heap peak and took 4.2–5.7 h on 12 threads, about 45 h of compute in all (two pauses, resumed from checkpoints).

**Unbiased analysis** ([analysis/bond220_analysis.sh](analysis/bond220_analysis.sh)). Same settings as F17, at 206, 211, 216 and 220 terms; the 161–200-term rows are F17's (same coefficients and settings). Full table and drift fits: [results/analysis/bond220_gate_report.md](results/analysis/bond220_gate_report.md).

| Quantity | 200 terms | 211 terms | 220 terms | Jensen 1999 |
| --- | --- | --- | --- | --- |
| γ (S) | 2.2777295 | 2.2777318 | 2.2777324 | 2.277730(5) |
| x_c (S) | 0.6447001848 | 0.6447001858 | 0.6447001859 | 0.644700185(5) |
| ν∥ (R1) | 1.7338481 | 1.7338494 | 1.7338496 | 1.733847(6) |
| x_c (R1) | 0.6447001868 | 0.6447001874 | 0.6447001875 | |
| 2ν⊥ (R2) | 2.1937067 | 2.1937051 | 2.1937048 | 2.193708(4) |
| x_c (R2) | 0.6447001897 | 0.6447001887 | 0.6447001885 | |
| γ + 2ν⊥ (μ₂₀) | 4.4714268 | 4.4714278 | 4.4714286 | 4.471425(15) |
| x_c (μ₂₀) | 0.6447001851 | 0.6447001855 | 0.6447001857 | |

- **Critical points converge further.** The spread of x_c over S, R1, R2 and μ₂₀ fell from 10.7 × 10⁻⁹ at 171 terms, to 4.9 × 10⁻⁹ at 200, to 2.8 × 10⁻⁹ at 220. R2 came down by another 1.2 × 10⁻⁹, and S and μ₂₀ rose by 1.1 and 0.6 × 10⁻⁹.
- **R2 has started to level off.** Its drift was 1.3–1.5 × 10⁻⁷ per term from 196 to 211 terms, then fell to 5 × 10⁻⁸ and 7 × 10⁻⁹ per term at 216 and 220. The fit over all lengths still does not decay, because of the 196–211 stretch. μ₂₀ now drifts by about 10⁻⁷ per term and carries 200–260 approximants per length, against 33–89 at 186–200.
- **μ₀₁ and μ₀₂ are no longer usable at these lengths.** Their approximant counts fall to 12–41 at 211–220 terms, and K = 3 often returns nothing. They are left out of the p_c window, as in F17.

**Non-physical singularities** ([analysis/nonphys.py](analysis/nonphys.py) `locate`; results/analysis/bond220_nonphys_loc_*.json, regenerated after fixes to the counting, F39, and to the root finding, F40). These are zeros of Q_K that most approximants of a series share (K = 2 and 3, 220 terms). Three complex pairs appear in all six series:

| Pair | Position | Modulus | Spread across approximants | Note |
| --- | --- | --- | --- | --- |
| A | −0.226098 ± 0.439912i | 0.4946 | 2 × 10⁻⁶ (μ₀₂) | Jensen's pair, −0.226 ± 0.440i; also where the ring zeros cluster (F9) |
| B | +0.00998 ± 0.47494i | 0.4750 | 1 × 10⁻⁴ | |
| C | +0.139 ± 0.451i | 0.471 | 1 × 10⁻³ | the nearest to the origin, so it sets the radius of convergence |

Beyond modulus 0.5, the remaining zeros spread along arcs on both sides of the imaginary axis, and different series place them differently. All three pairs are in S01 table 1 (checked against the paper, F20): A as −0.22605(10) ± 0.4400(1)i, and B and C as 0.0105(10) ± 0.475(1)i and 0.135(10) ± 0.455(10)i, the less accurate of his two sets. The positions here agree with his and are about 10× sharper for B and C.

**Fixing the pairs** ([analysis/bond220_nonphys.sh](analysis/bond220_nonphys.sh)). Q_K is forced to vanish at A, at A and B, or at A, B and C, together with their conjugates. Each pair adds two linear conditions (`da.approximant(fix=...)`), and x_c and the exponent stay free. The results at 220 terms, by K:

| Series | Fixed | K = 2: x_c, exponent | K = 3: x_c, exponent |
| --- | --- | --- | --- |
| R2 | none (unbiased, K pooled) | 0.6447001885, 2.1937048 | |
| R2 | A | 0.6447001887, 2.1937052 | 0.6447001884, 2.1937043 |
| R2 | A, B | 0.6447001887, 2.1937053 | 0.6447001886, 2.1937049 |
| R2 | A, B, C | 0.6447001888, 2.1937055 | 0.6447001881, 2.1937035 |
| μ₂₀ | none (unbiased, K pooled) | 0.6447001857, 4.4714286 | |
| μ₂₀ | A | 0.6447001850, 4.4714256 | 0.6447001862, 4.4714312 |
| μ₂₀ | A, B, C | 0.6447001851, 4.4714261 | 0.6447001862, 4.4714312 |

At 196–216 terms the pattern is the same. Fixing the pairs moves the R2 critical point by less than 3 × 10⁻¹⁰ and 2ν⊥ by less than 1.5 × 10⁻⁶, both smaller than the gap between K = 2 and K = 3. It also keeps the R2 drift with T. μ₂₀ keeps its gap between K = 2 and K = 3 (1.2 × 10⁻⁹ in x_c). **So the unbiased approximants already resolve these singularities.** They are not why R2 sits above the other series; the cause is more likely a confluent correction or the ratio's own structure.

**Conformal change of variable** ([analysis/bond220_conformal.sh](analysis/bond220_conformal.sh)). The series were re-expanded in z = x/(1 + bx) with b = 1 and 2. The re-expansion is exact and was checked numerically against the original series. With b = 2, A, B and C move outside |z_c|; with b = 1, C moves inside it (0.385 against 0.392). At 220 terms:

| Series | b | K = 2: x_c, exponent (kept) | K = 3: x_c, exponent (kept) |
| --- | --- | --- | --- |
| R2 | none | 0.6447001887, 2.1937052 (145) | 0.6447001884, 2.1937044 (205) |
| R2 | 1 | 0.6447001883, 2.1937041 (118) | 0.6447001884, 2.1937043 (169) |
| R2 | 2 | 0.6447001884, 2.1937044 (137) | 0.6447001883, 2.1937040 (157) |
| μ₂₀ | none | 0.6447001851, 4.4714259 (86) | 0.6447001862, 4.4714313 (117) |
| μ₂₀ | 1 | 0.6447001850, 4.4714256 (21) | 0.6447001863, 4.4714315 (50) |
| μ₂₀ | 2 | 0.6447001851, 4.4714257 (2) | 0.6447001863, 4.4714316 (34) |

The map leaves both series where they were: R2 moves by at most 4 × 10⁻¹⁰ in x_c and 1.1 × 10⁻⁶ in 2ν⊥ at fixed K, and μ₂₀ keeps its gap between K = 2 and K = 3 and loses most of its approximants. At 200 terms the mapped R2 (x_c = 0.6447001879–0.6447001888) is already nearer the 220-term values than the unmapped one (0.6447001889–0.6447001906), so the map may speed up R2's settling, but two lengths do not establish that. *Corrected (F40):* this paragraph first said that no approximant survived the map, and blamed the map. That was a numerical failure of the code.

**Biased estimates** (K = 2, all 220 terms; [results/analysis/bond220_biased.json](results/analysis/bond220_biased.json), [results/analysis/bond220_biased_x.json](results/analysis/bond220_biased_x.json)):

| Quantity | p_c = 0.64470018 | 0.644700185 | 0.64470019 | p_c where it equals Jensen's value (200 terms) |
| --- | --- | --- | --- | --- |
| γ (S) | 2.2778541 | 2.2777298 | 2.2777822 | 0.6447001850 (0.6447001844) |
| ν∥ (R1) | 1.7338159 | 1.7338429 | 1.7338513 | 0.6447001874 (0.6447001860) |
| γ + 2ν⊥ (μ₂₀) | 4.4713617 | 4.4714253 | 4.4714355 | 0.6447001850 (0.6447001843) |
| 2ν⊥ (R2) | 2.1936548 | 2.1936920 | 2.1937070 | |

The biased S and R1 ensembles are noisy at 220 terms (half-spreads of 10⁻⁵ to 10⁻⁴ away from 0.644700185), so their crossings carry about 10⁻⁹ of uncertainty. The biased R2 is sharp (half-spread 7 × 10⁻⁸ at 0.64470019), and its steep dependence on p_c (about 3 × 10⁻⁵ per 10⁻⁸) is unchanged.

**Verdict.**
- **p_c = 0.644700187(2).** This covers the unbiased S, R1, R2 and μ₂₀ critical points at 220 terms (0.6447001857–0.6447001885) and the biased crossings (0.6447001850–0.6447001874). The error is half of F17's. It agrees with Jensen's 0.644700185(5), and sits 2 × 10⁻⁹ above it.
- **γ = 2.277732(5) and ν∥ = 1.733850(3).** These are the unbiased values, with the p_c window propagated through dγ/dp_c ≈ 2.5 × 10³ and dν∥/dp_c ≈ 1.4 × 10³ (F17). Both agree with Jensen's; ν∥ now has half his error.
- **2ν⊥ = 2.193698(7), so ν⊥ = 1.096849(4).** Over the p_c window the biased R2 runs from 2.193692 to 2.193703, and the unbiased 2.1937048 at its own x_c is at the top. Jensen's 2.193708(4) lies 1.2 combined standard errors above (0.9 with twice the error of his ν⊥ = 1.096854(4); see F21). Since F17 the estimate has moved steadily down, away from his value.
- **The non-physical singularities are located but do not help.** All three pairs are in S01 table 1 (F20); A is confirmed to six digits, and B and C are about 10× sharper than his values. Building them in, either as fixed zeros or through a Möbius map, gives no clear gain for R2 or μ₂₀ at 220 terms. What still limits ν⊥ is the slow settling of R2 itself, which the last two lengths suggest has begun.

## F19. Site series to 190 terms, and p_c(site) from the 220-term bond exponents

**Question.** F13 ended with the site exponents still drifting toward the bond values. Do 32 more terms close the gap, and does the site critical point from universality sharpen when the F18 bond exponents are imposed?

**Series.** [results/series/site190.json](results/series/site190.json): S, μ₀₁, μ₀₂ and μ₂₀ to order 190 from nine 31-bit primes ([analysis/site190_queue.sh](analysis/site190_queue.sh)). The largest coefficient has 214 bits; eight primes carry it and the ninth verifies. The 158-term series (F13) is an exact prefix of all four.

**Cost.** Out of core with `--block 16`, 1024 shards and 12 threads. Peak 170 M states, a 24.7 GB peak layer on disk, a heap peak of 1.9 GB and 1.38 TB of disk traffic per prime. Each prime took 48–56 min, 7.6 h in all, about half the projected 13–15 h.

**Unbiased analysis** ([analysis/site190_analysis.sh](analysis/site190_analysis.sh)). F13 settings, at 166, 174, 182 and 190 terms, pooled with the 86–158-term rows in [results/analysis/site190_gate_report.md](results/analysis/site190_gate_report.md).

| Quantity | 158 terms | 174 terms | 190 terms | Jensen site, 158 | Bond (F18) |
| --- | --- | --- | --- | --- | --- |
| γ (S) | 2.2776138 | 2.2776804 | 2.2776764 | 2.27765(6) | 2.277732 |
| x_c (S) | 0.7054851493 | 0.7054851949 | 0.7054851968 | 0.70548515(20) | |
| ν∥ (R1) | 1.7338103 | 1.7338236 | 1.7338325 | 1.73381(4) | 1.733850 |
| x_c (R1) | 0.7054851803 | 0.7054851960 | 0.7054852045 | | |
| 2ν⊥ (R2) | 2.1937690 | 2.1937483 | 2.1937355 | 2.19377(5) | 2.193698 |
| x_c (R2) | 0.7054852635 | 0.7054852395 | 0.7054852295 | | |
| γ + 2ν⊥ (μ₂₀) | 4.4712699 | 4.4712993 | 4.4713515 | | 4.471430 |
| x_c (μ₂₀) | 0.7054851598 | 0.7054851780 | 0.7054851952 | | |

- **The site exponents keep closing on the bond values.** From 158 to 190 terms the gaps shrank: γ from −1.2 × 10⁻⁴ to −5.6 × 10⁻⁵, ν∥ from −4.0 × 10⁻⁵ to −1.8 × 10⁻⁵, 2ν⊥ from +7.1 × 10⁻⁵ to +3.8 × 10⁻⁵, and γ + 2ν⊥ from −1.6 × 10⁻⁴ to −7.9 × 10⁻⁵. Universality holds at this precision; the site lattice simply converges more slowly.
- **γ has stopped moving** (2 × 10⁻⁸ per term at 190), 5.6 × 10⁻⁵ below the bond value. ν∥ closes by 2.6 × 10⁻⁷ per term. **R2 is not slowing down**: 2ν⊥ falls by 7–9 × 10⁻⁷ per term over 174–190, and its drift fit, like μ₂₀'s, does not decay.
- **The critical points converge.** The spread over S, R1, R2 and μ₂₀ fell from 1.1 × 10⁻⁷ at 158 terms to 3.4 × 10⁻⁸ at 190. As on the bond lattice, R2's sits highest and is coming down.
- **More approximants survive.** S, R1, R2 and μ₂₀ have 150–300 per length at 190 terms, against 48–73 at 158. μ₀₁ and μ₀₂ have 73–94.

**The site critical point from universality.** Biased approximants (K = 2, all 190 terms), scanning x_c and locating where each site exponent equals a bond value. A coarse grid ([results/analysis/site190_biased.json](results/analysis/site190_biased.json), [results/analysis/site190_biased_x.json](results/analysis/site190_biased_x.json), steps of 5 × 10⁻⁸) was refined for R1 and R2 to steps of 2.5 × 10⁻⁸ ([results/analysis/site190_biased_fine_R1.json](results/analysis/site190_biased_fine_R1.json), [results/analysis/site190_biased_fine_R2.json](results/analysis/site190_biased_fine_R2.json)).

| Series | Bond exponent imposed | 158 terms (J99 value) | 190 terms, J99 value | 190 terms, F18 value |
| --- | --- | --- | --- | --- |
| μ₀₂/μ₀₁ | ν∥ = 1.733847 / 1.733850 | 0.70548523 | 0.70548522 | 0.70548522 |
| μ₂₀μ₀₂/μ₀₁² | 2ν⊥ = 2.193708 / 2.193698 | 0.70548520 | 0.70548521 | 0.70548520 |

- The biased curves are sharp near the crossings (half-spreads 1–2 × 10⁻⁶ at 0.705485225), and both rise by about 1–1.3 × 10⁻⁵ per 10⁻⁸ in x_c. The F18 bond errors (±3 × 10⁻⁶ in ν∥, ±7 × 10⁻⁶ in 2ν⊥) therefore move the crossings by ±3 and ±5 × 10⁻⁹.
- With Jensen's bond values the two crossings are 1.2 × 10⁻⁸ apart. With the F18 values they are 2.2 × 10⁻⁸ apart, because the lower F18 2ν⊥ pulls the R2 crossing down. The site R2 is still drifting, so this separation is not yet evidence against the F18 2ν⊥.
- The biased S and μ₂₀ exponents now have a minimum near x_c = 0.7054852 (2.277657 and 4.471340), just below the bond values, so each crosses them twice, about 2 × 10⁻⁸ either side. At 158 terms they had a maximum instead (F13). Neither gives a clean crossing, and as in F13 they are not used.

**Verdict.**
- **p_c(site) = 0.70548521(2).** This covers the R1 and R2 crossings with either set of bond values (0.70548520–0.70548522), widened for the bond errors and the remaining site drift. The unbiased critical points at 190 terms (0.70548520–0.70548523) agree. Jensen's biased estimate is 0.70548522(4); the error is now half of his.
- **Universality** holds to the precision of the site series: every site exponent at 190 terms sits within 8 × 10⁻⁵ of the bond value and is still moving toward it.
- **The site lattice does not improve the exponents.** Its gaps to the bond values are 5–11× larger than the bond errors of F18, and R2 is still drifting linearly. The exponents come from the bond lattice; the site series gives p_c(site).

## F20. Closing the bond analysis: scaling relations, a second ν⊥ estimator, and S01 table 1

**Question.** Three loose ends from F18: the scaling-relation check of the plan (M5), whether R2's high critical point is a property of the ratio R2 itself, and whether the non-physical pairs B and C are new.

**Scaling relations.** In 1+1 dimensions hyperscaling gives β = (ν∥ + ν⊥ − γ)/2. (REVIEW's table had 2ν⊥ for ν⊥ in this formula; corrected.) From the F18 values:

| Quantity | This work (220 terms) | Jensen 1999 |
| --- | --- | --- |
| β = (ν∥ + ν⊥ − γ)/2 | 0.276484(4) | 0.276486(8) |
| δ = β/ν∥ | 0.159462(3) | 0.159464(6) |
| z = ν∥/ν⊥ | 1.580755(6) | 1.580745(10) |

- The inputs share most of their error through p_c, and it nearly cancels: with dγ/dp_c ≈ 2.5 × 10³, dν∥/dp_c ≈ 1.4 × 10³ and dν⊥/dp_c ≈ 1.5 × 10³ (F17, F18), dβ/dp_c ≈ 2 × 10². The quoted errors treat the F18 errors as independent, so they are conservative.
- z is the most stable combination. At the three fixed p_c values of the F18 biased scan (0.64470018, 0.644700185, 0.64470019) it is 1.5807554, 1.5807533 and 1.5807501. β from the same scans is 0.27639–0.27648, but the biased S there is noisy (F18), so the unbiased value is quoted.
- *Corrected (issue 1):* z was first quoted as 1.580753(4), which is the biased-scan value at p_c = 0.644700185 and not what the F18 values give. Like β and δ, it is now computed from the F18 values with independent errors: 1.5807554 ± 0.0000057.
- All three agree with Jensen's derived values.

**A second estimator of 2ν⊥** ([analysis/r3_check.py](analysis/r3_check.py); results/analysis/bond220_r3_*.json). R3 = μ₂₀/S has the same leading exponent as R2 = μ₂₀μ₀₂/μ₀₁², but its correction terms come from S and μ₂₀ only, not from μ₀₁ and μ₀₂. Unbiased, gate settings:

| Terms | R3, K = 2: x_c, 2ν⊥ | R3, K = 3: x_c, 2ν⊥ | R2, K pooled (F17, F18) |
| --- | --- | --- | --- |
| 200 | 0.6447001892, 2.1937069 | 0.6447001889, 2.1937054 | 0.6447001897, 2.1937067 |
| 211 | 0.6447001889, 2.1937062 | 0.6447001886, 2.1937049 | 0.6447001887, 2.1937051 |
| 220 | 0.6447001887, 2.1937058 | 0.6447001884, 2.1937048 | 0.6447001885, 2.1937048 |

Biased at 220 terms, R3 gives 2.1935587, 2.1936748 and 2.1937055 at p_c = 0.64470018, 0.644700185 and 0.64470019, against R2's 2.1936548, 2.1936920 and 2.1937070. Only 38 R3 approximants per K survive at 220 terms, against about 200 for R2.

- **The two estimators agree** on the critical point to 3 × 10⁻¹⁰ and on 2ν⊥ to 1 × 10⁻⁶, at every length. So R2's high critical point (0.6447001885, against 0.6447001857–0.6447001875 for S, R1 and μ₂₀) is not an artefact of the ratio's own structure. It belongs to the ν⊥ singularity as these series see it.
- **The F18 explanation is weakened.** F18 suggested a confluent correction. But S01 §4.1 reports the leading correction exponent consistent with Δ₁ = 1 (Baker–Hunter and Adler–Moshe–Privman) and "no signs of non-analytic corrections to scaling". Differential approximants absorb analytic corrections, so neither explanation is established. The 2.8 × 10⁻⁹ spread of critical points is still shrinking (F18) and remains the main limit on ν⊥.
- **2ν⊥ hinges on p_c.** At the R2/R3 critical point 2ν⊥ ≈ 2.193705, near Jensen's 2.193708(4). At p_c = 0.644700187 the biased R2 and R3 give 2.193698 and 2.193687. The F18 range 2.193698(7) stands, with R3 adding no new constraint because of its steeper p_c dependence and fewer approximants.

**S01 table 1** (checked against the arXiv text of S01). Jensen lists two sets of bond non-physical singularities: set 1, "quite accurate", −0.51670(3) and −0.22605(10) ± 0.4400(1)i; set 2, 0.135(10) ± 0.455(10)i and 0.0105(10) ± 0.475(1)i. The site entries are −0.451952165(8) and −0.2661783(4) ± 0.3847813(4)i (set 1), and −0.0525(5) ± 0.4840(5)i and 0.085(15) ± 0.500(15)i (set 2).

| Pair | F18 (220 terms) | S01 table 1 |
| --- | --- | --- |
| A | −0.226098 ± 0.439912i | −0.22605(10) ± 0.4400(1)i |
| B | +0.00998 ± 0.47494i | 0.0105(10) ± 0.475(1)i |
| C | +0.139 ± 0.451i | 0.135(10) ± 0.455(10)i |

All three agree with his. B and C are his set 2, not new; at 220 terms they are about 10× sharper than his values. The negative-axis point −0.51670 was outside the F18 search, which kept only zeros with imaginary part above 10⁻³.

**Verdict.** The bond analysis closes with p_c = 0.644700187(2), γ = 2.277732(5), ν∥ = 1.733850(3), ν⊥ = 1.096849(4), β = 0.276484(4) and z = 1.580755(6), all consistent with Jensen's values; p_c, ν∥, β and δ have about half his errors. The open question is the 2.8 × 10⁻⁹ gap between the ν⊥ critical point and the others, which a second estimator confirms is real at 220 terms.

## F21. Exact-form tests at the new precision, and exact exponents at the non-physical singularities (M6)

**Question.** Do any proposed exact values survive the 220-term estimates? Does a simple closed form fit any estimate beyond chance? Are the exponents at the non-physical singularities exactly simple, as S01 §4.3 suggests?

**Published proposals** ([analysis/exact_forms.py](analysis/exact_forms.py); [results/analysis/exact_forms.json](results/analysis/exact_forms.json)). Distances use the F16–F20 errors, and Jensen's in brackets:

| Proposal | Value | This work | Distance (J99) |
| --- | --- | --- | --- |
| γ = 41/18 (S08) | 2.2777778 | 2.277732(5) | +9σ (+10σ) |
| ν⊥ = 79/72 (S08) | 1.0972222 | 1.096849(4) | +93σ (+92σ) |
| ν∥ = 26/15 (S08) | 1.7333333 | 1.733850(3) | −172σ (−86σ) |
| z implied by S08, 1872/1185 | 1.5797468 | 1.580755(6) | −168σ (−100σ) |
| β implied by S08, 199/720 | 0.2763889 | 0.276484(4) | −24σ (−12σ) |
| β = (1 − 1/√5)/2 (N08) | 0.2763932 | 0.276484(4) | −23σ (−12σ) |
| p_c = (√5 − 1)/2 (N08) | 0.618034 | 0.644700187(2) | far |
| τ₁ = 1 (S02) | 1 | 1.00012(1) | −12σ (−7σ) |

Every proposal is excluded. ν∥, β, z and τ₁ are now excluded by 1.7–2 times as many standard errors as in 1999, and γ and ν⊥ by about as many. (Corrected, issue 3: Jensen's ν⊥ is taken with the error he prints for it, 1.096854(4). His eq. 15 also has 2ν⊥ = 2.193708(4), which would halve to an error of 2 × 10⁻⁶ and was used here before. The errors he derives for β and z, 8 × 10⁻⁶ and 10⁻⁵, follow from 4 × 10⁻⁶.) The N08 forms were offered as approximations, and they fail as such.

**Simple-form search.** The class was fixed before matches were inspected: rationals p/q with q ≤ 200, and quadratic surds (a ± b√d)/c with d squarefree, 2 ≤ d ≤ 30, and |a|, b, c ≤ 12. The quantities were γ, ν∥, ν⊥, β, δ, z, τ₁, p_c(bond) and p_c(site). The expected number of chance matches within k standard errors is the class's local density (counted within ±0.01 of each estimate) times 2kσ.
- At k = 2 the expected total over all nine quantities is 2.6: 0.08–0.41 per exponent per class, and below 10⁻³ for either critical point.
- One match was found: ν⊥ ≈ (10 + √10)/12 = 1.0968565, at 1.9σ. That is what chance predicts (0.12 expected for ν⊥ in the surd class), and ν⊥ is the estimate most tied to p_c (F20), so it is not a claim.
- No rational with q ≤ 200 lies within 3σ of any estimate. **No simple closed form in this class fits any bulk exponent, the wall exponent or either critical point beyond chance.**

**Exponents at the non-physical singularities** ([analysis/nonphys_exponents.py](analysis/nonphys_exponents.py), [analysis/nonphys_exponents.sh](analysis/nonphys_exponents.sh); results/analysis/{bond220,site190}_nonphys_exp_*.json). Every approximant of the unbiased ensemble (K = 2, 3; L = 0–10; the last 10 values of M) contributes the zero of Q_K nearest each point of S01 table 1. That zero is refined by Newton's method in complex ball arithmetic and dropped if another zero lies within 0.002. The exponent then comes from the indicial equation at the zero, as for γ. Here λ is quoted in the convention of the physical exponents, f ~ (1 − x/x_s)^(−λ). **S01 quotes these with the opposite sign** (his site S value 1/2 is −1/2 here). Values are ensemble medians with half the 68% spread, K = 3 at the longest length unless noted; Im λ is zero at N, at most 4 × 10⁻⁵ at site A (2 × 10⁻⁴ for μ₂₀) and 2 × 10⁻² at bond A. At pair B it is 0.03–0.06 (site) and 0.05–0.3 (bond), about the size of the spreads.

*Rerun (F41):* the table and the text below use the corrected root finding. The changes are small and mostly on the bond lattice.

| Point | Position (this work) | S | μ₀₁ | μ₀₂ | μ₂₀ |
| --- | --- | --- | --- | --- | --- |
| site N | −0.4519521645(10) | −0.4999990(3) | +0.500002(1) | +1.500003(2) | +0.499995(2) |
| site A | −0.26627809(2) ± 0.38478114(1)i | −2.99992(9) | −1.99989(4) | −0.99990(4) | −1.9998(5) |
| site B | −0.05240(1) ± 0.48407(1)i | −6.48(5) | −5.49(3) | −4.51(2) | −5.51(12) |
| bond A | −0.226096(3) ± 0.439912(3)i | −3.01(2) | −2.00(1) | −0.999(5) | −2.02(3) |
| bond B | +0.0100(1) ± 0.4749(1)i | −6.5(3) | −5.6(2) | −4.54(7) | −5.5(3) |
| bond N | −0.516707 to −0.516721 | +0.074(3) | +1.048(3) | +2.026(4) | +1.015(2) |

- **Site N is exact to 2 × 10⁻⁶.** The exponents are −1/2, +1/2, +3/2 and +1/2: S has a square-root zero, (1 − x/x_s)^(1/2), and the moments diverge. S01 had them to 0.1%; at 190 terms they hold to a few parts in 10⁶ and tighten with length (S: −0.499993, −0.499997, −0.499999 at 150, 170 and 190 terms).
- **Pair A is integer on both lattices: −3, −2, −1, −2.** A non-positive integer λ = −n is a singularity only with a logarithm, so the forms are (1 − x/x_s)^n log(1 − x/x_s) with n = 3, 2, 1, 2. On the site lattice they hold to 1 × 10⁻⁴, with the small offset (all values sit about 10⁻⁴ above the integer) shrinking with length, as expected when approximants imitate a logarithm. The bond values agree to 1%, which confirms S01's remark that the bond pair "seem[s] to be identical" to the site one.
- **Pair B, new in the bulk: −13/2, −11/2, −9/2, −11/2 on both lattices.** S01 obtained no exponents for its "set 2" singularities, but S02 gives integers at the same bond pair next to a wall (F35). At 190 site terms they are half-integers to 1% (S −6.48(5), μ₀₁ −5.49(3), μ₀₂ −4.51(2), μ₂₀ −5.51(12)), and the bond values agree within their 5% errors. The ratio series R1 and R2 give −4.50(3) on the site lattice, as they should: a ratio of two series whose singular parts vanish carries the stronger (less smooth) of the two, here μ₀₂'s.
- **Pair C** is not resolved: its exponent scatters by ±2 or more on both lattices.
- **One pattern holds at every resolved point, on both lattices.** The exponents of S, μ₀₁, μ₀₂ and μ₂₀ are λ, λ + 1, λ + 2 and λ + 1. Each power of t in a moment adds exactly 1, and the second moment in x also adds exactly 1. In the language of the physical exponents this means "ν∥ = 1 and 2ν⊥ = 1", that is, diffusive scaling with z = 2 at the non-physical singularities, against z = 1.5808 at p_c. *Inference*, not shown: these points behave as if the cluster grows ballistically in time and diffusively in space, so the moments pick up integer and half-integer shifts and no anomalous exponent.
- **The bond negative-axis point N is not simple.** S gives +0.074(3), stable from 180 to 220 terms (0.0737, 0.0745, 0.0741), so it is not the logarithm (λ = 0) that S01 suggested. μ₀₂ is 2.026(4), 6 spreads from 2. The series also disagree on where the point is: S places it at −0.5167206, μ₀₁ at −0.5167100, and μ₀₂ and μ₂₀ at −0.5167065 and −0.5167069. That is 3–13 times the spread within each series. The steps between series (0.97, 0.98 and 0.94) are close to the pattern's 1. The likeliest reading is a singularity that K ≤ 3 approximants cannot represent exactly, such as logarithmic factors or two singularities close together. S01's −0.51670(3) covers all the positions.
- **A discrepancy with S01 table 1.** The site pair A is printed there as −0.2661783(4) ± 0.3847813(4)i. The imaginary part agrees with this work's 0.38478114(1), but the real part is 1.0 × 10⁻⁴ away from −0.26627809(2), which is 250 of his error bars. Every site series puts it there, with spreads near 10⁻⁸. Changing one digit, to −0.2662783(4), restores agreement, so this is most likely a typo in the table. The arXiv PDF prints the same value (F35). It should be checked against the printed paper before the write-up cites it.

**Verdict.**
- The physical exponents show no exact structure. Every published proposal is excluded, and a declared search finds only the chance-level number of near matches.
- The non-physical singularities do have exact structure. Site N carries half-integers to 2 × 10⁻⁶; pair A carries integers with logarithms on both lattices; pair B carries half-integers, a new result.
- At every resolved point the four moments step by exactly 1, which is diffusive scaling. The bond point N is the exception and needs either longer series or approximants built for logarithms.
- This is the strongest exact structure found in the project. It is a natural target for the strip-haruspicy route (M6), since the ring zeros already cluster at pair A (F9).

## F22. No linear, algebraic or polynomial ODE at 220 terms (M6)

**Question.** F6 excluded small linear ODEs for the 146-term bond series. Does the exclusion grow with the 220-term bond, 190-term site and 130-term wall series? Do the series satisfy an algebraic equation, or a polynomial (non-linear) ODE?

**Method** ([analysis/guess.py](analysis/guess.py), [analysis/guess_all.sh](analysis/guess_all.sh); results/analysis/guess_*.{txt,json}).
- **The relation.** For each class, a set of basis series g_c built from f, and a relation Σ_c P_c(x) g_c = 0 with deg P_c ≤ d. The classes are:
  - **linear:** g = f, θf, …, θᵏf, a linear ODE of order k (D-finiteness);
  - **inhomogeneous:** the linear basis plus 1;
  - **algebraic:** g = 1, f, …, fʳ, so P(x, f) = 0;
  - **D-algebraic:** g = every monomial of total degree ≤ g in f, θf, …, θᵏf, so P(x, f, θf, …, θᵏf) = 0, a polynomial ODE.
- **The solve.** The verified integer series are reduced modulo the two primes below 2⁶². The first m(d + 1) + 10 coefficient equations are solved, so any solution is over-determined by 10 equations. A trivial nullspace for both primes excludes a relation over ℚ.
- **The shapes.** Every shape is tested at the largest d the data allow: k = 0–110 for the linear classes, r = 1–110 for the algebraic one, and every (k, g) with g ≥ 2 that fits for the D-algebraic one. Together these cover the whole order–degree trade-off (M14). A minimal operator too large for the box can still have a non-minimal left multiple that fits, and the sweep over all orders tests every such multiple.
- **Self-test** ([results/analysis/guess_selftest.txt](results/analysis/guess_selftest.txt)), at N = 221, the bond length:
  - every known positive is found at its true size: central binomials (linear 1, 1), Apéry's ζ(3) numbers (linear 3, 2), Catalan (algebraic 2, 1), Motzkin (algebraic 2, 2), and the Riccati series y′ = 1 + xy² (D-algebraic (1, 2), d = 2), which is not D-finite;
  - the Apéry × Catalan product is found within order 11;
  - Apéry at (2, 2), the Riccati series as a linear ODE of order 6, and a random series in every class are correctly negative.

**Result: no candidate in any class, for any series.** 5,126 series–shape pairs were tested over bond S, μ₀₁, μ₀₂, μ₂₀ (220 terms), the same four site series (190 terms), and the six wall series T, S, mx1, mx2, mt1, mt2 (130 terms). Every linear ODE with (k + 1)(d + 1) ≤ 211 (bond), 181 (site) or 121 (wall) is excluded, and the same bound holds for every algebraic shape and every D-algebraic monomial count. F6 reached 137. The largest degree excluded, for the bond series (site and wall in brackets):

| Class | Shape → largest degree d excluded |
| --- | --- |
| Linear ODE, order k | k = 1: 104 (89, 59); 3: 51 (44, 29); 6: 29 (24, 16); 10: 18 (15, 10); 20: 9 (7, 4); 50: 3 (2, 1) |
| Inhomogeneous linear | k = 1: 69 (59, 39); 10: 16 (14, 9) |
| Algebraic, degree r in f | r = 2: 69 (59, 39); 4: 41 (35, 23); 8: 22 (19, 12); 16: 11 (9, 6); 50: 3 (2, 1) |
| Polynomial ODE, order k, degree g in f and its derivatives | (1, 2): 34 (29, 19); (1, 4): 13 (11, 7); (1, 8): 3 (3, 1); (2, 2): 20 (17, 11); (2, 4): 5 (4, 2); (3, 3): 5 (4, 2); (4, 2): 9 (7, 4); (6, 2): 4 (4, 2); (10, 2): 1 (1, 0) |

**What this does and does not show.**
- **The exclusion is real but bounded.** It holds for every shape in the box, and only there. Known D-finite lattice series often need operators far outside it: the Ising χ̃⁽⁵⁾ ODE has order 33 (F6), already outside the box at any degree above 5. So this is not evidence that the series are not D-finite. A proof of that needs another route. F23 and F24 supply one for the anisotropic series only.
- **The algebraic and polynomial-ODE exclusions are new for DP.** They rule out the kinds of closed form that appear for directed animals, which are algebraic (S17). Any first- or second-order polynomial ODE of modest degree in x is ruled out, Riccati equations included.
- **Size per term.** The bound grows by about one unknown per added term: 137 at 146 terms, 211 at 220. Doubling the length doubles the box but does not change its character.

**Verdict.** None of the bond, site or wall series satisfies a linear ODE, an algebraic equation or a polynomial ODE within boxes of up to 211 unknowns. The tool finds every planted relation of these kinds at the same length. The exact structure found in this project stays at the non-physical singularities (F21), not in a small closed equation for the series.

## F23. Haruspicy for anisotropic DP: cyclotomic denominators, with a new order every second term (M6)

**Question.** Can the strip-haruspicy route (S16) be run for DP, and what does it cost? Do the width-restricted generating functions show the pole structure that Rechnitzer's non-D-finiteness argument needs?

**The ring route does not serve, and is expensive.** F9 computed ring functions S_L(p).
- *Cost* ([analysis/strip_cost.py](analysis/strip_cost.py)). Exact det(I − T_L) up to L = 11 gives degree ≈ 0.70 · N · L and about 0.41 bits per degree, where N is the number of states. The cost per prime is degree × N³/3, about ×30 per site. Assuming 10¹⁰ modular multiply-adds per second on 12 cores, the exact determinants take about 4 h at L = 14, 3 days at 15, 2.5 months at 16 and about a century at 18. Memory and disk are negligible. The F9 "cancellation" is exactly the reflection-antisymmetric sector: S_L sees only states up to rotation and reflection.
- *Logic.* Rechnitzer's criterion (S16, Theorem 5) concerns an anisotropic expansion f(x, y) = Σₙ Hₙ(x) yⁿ with rational Hₙ. If f is D-finite in y, the union of the poles of all Hₙ has only finitely many accumulation points. Ring functions are finite-size approximations to S, not coefficients of it. Their zeros densifying on curves is generic even for D-finite functions: Fisher zeros of the 2D Ising model on strips fill out circles, yet its free energy is D-finite. So ring poles cannot carry the argument.

**The anisotropic setting** ([analysis/aniso_hn.py](analysis/aniso_hn.py)). Give each site's straight parent bond probability p and its diagonal parent bond probability q; q = p is ordinary bond DP. Write the mean cluster size as S(p, q) = Σₙ Hₙ(p) qⁿ.
- **Rationality.** Each site contributes q-degree at most 1. A site joins the cluster only through a q bond, so at q-degree n every occupied set lies within positions 0..n of the seed.
- **The q⁰ transfer matrix.** T₀ (straight bonds only) is a tensor product of [[1, 0], [1 − p, p]] over sites. It acts on f_S(A) = [S ⊆ A] as p^|S|, so (I − T₀)⁻¹ is a Möbius transform, division by 1 − p^|S|, and a zeta transform.
- **The recursion.** Expanding (I − T(q)) v = |A| in q gives (I − T₀) v_j = Σ_{i≥1} T_i v_{j−i}, and Hₙ = vₙ({0}).
- **The denominator bound.** So Hₙ is rational, with denominator dividing Π_{k≤n+1} (1 − p^k)^{n+1}. Its poles are roots of unity of order at most n + 1, which is the same structure as directed bond animals (S16).

**Prior art.** Jensen computed H₁–H₂₃ for anisotropic DP and saw the same build-up of roots of unity. It is reported in Guttmann 2000 (S20, §10) without details, so this section reproduces that observation with exact denominators (see F24).

**Method.** Hₙ is evaluated at 156–720 points modulo two 28-bit primes. T is applied site by site, and each q-order is restricted to the positions it can reach. The function is then rebuilt by rational reconstruction (extended Euclid on the interpolant, with at least 12 spare points), and its denominator is factored into cyclotomic polynomials Ψ_d. The two primes must agree. A slower dense engine (`--engine dense`, explicit transition lists) gives identical results to n = 12.

**Checks.**
- H₀ = 1/(1 − p).
- Reflection symmetry S(p, q) = S(q, p): [p^m]Hₙ = [p^n]H_m for all m, n ≤ n_max.
- An independent forward Domany–Kinzel iteration in two variables agrees through total degree 10.
- At q = p, Σ Hₙ reproduces the verified bond series through p^{n_max}.

**Result** (results/analysis/aniso_hn{10,12,16,20}.json). Through n = 20 every denominator is

  den Hₙ = Π_{d ≤ ⌊n/2⌋+1} Ψ_d^{n+3−2d} = L₁ L₁ L₂ L₂ L₃ L₃ ⋯ (n + 1 factors), with L_m = lcm(1 − p, …, 1 − p^m),

and the numerator degree is the denominator degree minus 2 (for n ≥ 2):

| n | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| new factor | Ψ₁ | Ψ₂ | Ψ₃ | Ψ₄ | Ψ₅ | Ψ₆ | Ψ₇ | Ψ₈ | Ψ₉ | Ψ₁₀ | Ψ₁₁ |
| denominator degree | 1 | 4 | 10 | 20 | 36 | 58 | 88 | 128 | 178 | 238 | 312 |

- **A new cyclotomic order enters at every even n.** Ψ_k first appears in H_{2k−2}, as a simple factor, and its multiplicity then grows by 1 with each n. This is exactly the index at which Rechnitzer finds Ψ_k for directed bond animals (S16, Theorem 6).
- *Corrected ([issue 11](https://github.com/bitflora/directed-percolation/issues/11), found and fixed by J. Fowler with codex in [PR 12](https://github.com/bitflora/directed-percolation/pull/12)):* the `new_orders` field of the JSON reports listed an order only if it appeared at the a-priori bound, d = n + 1, so it was empty for every n ≥ 1. It now lists each order at its first appearance, as in the table above. The denominators and degrees were always right, and no result used the field. The stored n = 10, 12 and 16 reports equal fresh runs of the fixed script. For n = 20 only this field was recomputed, from the stored denominators. The regression test is [analysis/test_aniso_hn.py](analysis/test_aniso_hn.py).
- **Cancellation is real.** The a-priori bound allows Ψ_k from H_{k−1} on, with multiplicity up to n + 1. Everything beyond the pattern cancels, for example the 1/(1 − p²) that two strands would give in H₁. So which factors survive is a statement about DP's signs, not about the state space.

**What this gives.**
- *Conditional theorem.* If Ψ_k survives in some Hₙ for infinitely many k, as it does here for every k ≤ 11, the pole set is dense on |p| = 1. It then has infinitely many accumulation points, and by S16 Theorem 5, S(p, q) is not D-finite in q. By the reflection symmetry, it is not D-finite in p either.
- *What remained was the proof that Ψ_k does not cancel in H_{2k−2}, for every k.* This is the analogue of Rechnitzer's Theorem 6, and it is given in F24. The data give two hints. The surviving pole is simple at first appearance. It also appears only at q-degree 2(k − 1), twice the k − 1 needed to create k strands. A natural attack is to isolate the configurations that produce the simple pole at a primitive k-th root of unity and show that their residue is nonzero.
- *Scope.* Like Rechnitzer's result, this concerns the anisotropic function. The isotropic S(p) = S(p, p) is not covered, since a specialization of a non-D-finite function can be D-finite.
- *Prior art to check.* Guttmann and Enting (PRL 1996; Discrete Math. 2000) proposed this denominator pattern as a numerical solvability test. Whether they or later authors applied it to DP has not been checked.

**Cost.** n = 12 takes 2 s, n = 16 takes 1 min and n = 20 takes 41 min on 10 workers (720 points per prime, 2²¹ states), with a few GB of RAM and no disk. The work grows as about 2ⁿ · n² per point. The dense engine's transition lists grow ×3.3 per n and stop near n = 13.

## F24. Proof: the anisotropic DP mean cluster size is not D-finite (M6)

**Theorem.** In bond directed percolation on the directed square lattice, give straight bonds probability p and diagonal bonds probability q. Let S(p, q) = Σₙ Hₙ(p) qⁿ be the mean cluster size of the origin. Then:
1. every Hₙ is rational, and its denominator divides Π_{d ≤ ⌊n/2⌋+1} Ψ_d^{n+3−2d};
2. for every k ≥ 1, each primitive k-th root of unity is a simple pole of H_{2k−2}, and

   H_{2k−2}(p) = (−1)^{k−1} p^{k(k−1)} / ((1 − p^k) Π_{j<k} (1 − p^j)²) + (terms whose poles are roots of unity of order < k);
3. S(p, q) is not D-finite in q over ℚ(p). By the reflection symmetry S(p, q) = S(q, p), it is not D-finite in p either.

The computation in F23 found exactly this structure. It did not show where it comes from; the proof below does.

**Proof.**

*Path-union expansion.* P(0 → x) is the probability that some directed path from 0 to x is open. Inclusion–exclusion over sets of paths gives P(0 → x) = Σ_G d(G) Π_{e∈G} p_e. The sum runs over subgraphs G that are unions of directed paths from 0 to x. By the Satyanarayana–Prabhakar theorem for acyclic directed s–t graphs whose every edge lies on an s–t path, d(G) = (−1)^{c(G)} with c = E − V + 1; this is F1's sign rule. It holds for arbitrary bond probabilities. Summing over x, Hₙ = Σ_G (−1)^{c(G)} p^{s(G)}, over path-union graphs G with exactly n diagonal bonds and any sink. Here s(G) is the number of straight bonds, and the single vertex counts, with weight 1. For each monomial only finitely many G contribute.

*Slices and layers.* Let V_t be G's vertices at time t, j_t = |V_t|, and let layer t (bonds from t to t + 1) have s_t straight and d_t diagonal bonds. Every vertex before the sink has an out-bond, every vertex after the origin has an in-bond, and straight bonds pair vertices in the same column. Hence j_t ≤ s_t + d_t and j_{t+1} ≤ s_t + d_t, with s_t ≤ min(j_t, j_{t+1}), so |j_{t+1} − j_t| ≤ d_t.

*Plain layers.* A layer with d_t = 0 has V_{t+1} = V_t, with every vertex continued straight. Deleting all such layers maps G to a plain-free path-union graph G′ with E ≤ n layers and slices j₀ = 1, …, j_E = 1. Conversely, inserting ℓ_i ≥ 0 plain layers at each slice of G′ recovers every G exactly once. An inserted layer multiplies the weight by p^{j_i} and does not change c. So

  Hₙ = Σ_{G′} (−1)^{c(G′)} p^{s(G′)} Π_{i=0}^{E} 1/(1 − p^{j_i}),

a finite sum, which proves rationality.

*Multiplicity bound.* Ψ_d can come only from slices with j_i ≥ d. Let a and b be the first and last such slices. Rising from j = 1 to d needs at least d − 1 diagonal bonds before a, falling back needs d − 1 after b, and each of the b − a layers between them needs at least one. So the number of such slices is b − a + 1 ≤ n − 2d + 3. Since j_i ≤ n/2 + 1 in every slice, d ≤ ⌊n/2⌋ + 1. This proves part 1.

*The unique extremal graph.* Take n = 2k − 2. A slice with k | j_i needs j_i = k, so the bond budget is tight. There is exactly one slice with j = k, and every layer before it rises and every layer after it falls by exactly d_t.
- **A tight rising layer** has s_t = j_t and adds the columns D + 1 for some D ⊆ V_t with (D + 1) ∩ V_t = ∅. From V₀ = {0}, induction gives V_t = {0, …, t}: each layer splits only the rightmost strand, with weight p^j q at j strands, sign +1.
- **A tight falling layer** gives V_{t+1} = V_t ∖ M, where every column in M ends with a single diagonal bond into M + 1 ⊆ V_t ∖ M. Suppose V_{t+1} had a gap. Sets only shrink, and a column c can be removed only while c + 1 is occupied. Then the largest column below the gap and the largest column overall could never be removed, and the graph could never reach its single sink. So V_{t+1} is an interval. Removing a set M from an interval {s, …, k − 1} leaves an interval only if M is a prefix or a suffix. A suffix contains k − 1, whose target k is empty. A prefix of length ≥ 2 contains both s and s + 1. So M = {s}: each layer merges the leftmost strand, with weight p^(j−1) q at j strands, and one vertex of in-degree 2 (sign −1).

So exactly one G′ (the "diamond") has a slice divisible by k. Its slices are 1, 2, …, k, …, 2, 1, its weight is p^{k(k−1)}, and its sign is (−1)^{k−1}. Every other G′ has all slices < k, so its poles are roots of unity of order < k. This gives the displayed formula. At a primitive k-th root of unity ζ, the diamond term has a simple pole with residue proportional to ζ^{k(k−1)} / Π_{j<k}(1 − ζ^j)² ≠ 0, which proves part 2.

*Non-D-finiteness.* By part 2 the poles of the Hₙ include every root of unity, a set dense on |p| = 1. It therefore has infinitely many accumulation points. Rechnitzer's criterion (S16, Theorem 5, quoted there from his earlier work) says that if Σ yⁿ Hₙ(x) is D-finite in y with rational Hₙ, the poles of all the Hₙ have only finitely many accumulation points. That proves part 3. ∎

**Numerical confirmation** ([analysis/aniso_proof_check.py](analysis/aniso_proof_check.py)). For k = 2–9 and both primes:
- H_{2k−2} has Ψ_k exactly once;
- H_{2k−2} − Δ_k, with Δ_k the diamond term, has no Ψ_k left, so the diamond alone carries the whole pole;
- every multiplicity respects the bound n + 3 − 2d.

F23's data (n ≤ 20) show the bound is attained for every d. That equality is proved here only at its first instance, d = k, n = 2k − 2. F25 proves it for every even d and reduces odd d ≥ 3 to the non-vanishing of an explicit signed walk count. F36 proves it for d = 1.

**Why it is easier than for directed animals.** In the Domany–Kinzel transfer matrix the bound is weaker: Ψ_k could appear from H_{k−1} on, and F23's data show heavy cancellation. In the path-union picture, every graph must reconverge to a single sink. That forces each extra strand to be paid for twice, and at the threshold n = 2k − 2 it leaves a single extremal graph, so nothing can cancel. Rechnitzer's proof for directed bond animals needs a more delicate non-cancellation argument (S16, Theorem 6).

**Scope and caveats.**
- The result concerns the anisotropic function. The isotropic S(p) = S(p, p) is not covered, and a specialization of a non-D-finite function can be D-finite (S16 makes the same point).
- The same argument applies to the moments μ₀₁, μ₀₂ and μ₂₀. Their extra weights raise the pole orders, but the diamond still dominates (proved in F37, which also excludes nonlinear differential equations).
- *Prior art* (S19–S21, read November 30, 2026; the 1996 letter from its abstract only):
  - **The computation is not new.** Guttmann 2000 (S20, §10) reports that Jensen obtained the anisotropic DP coefficients H₁, …, H₂₃ and that they show "the characteristic build-up of denominator zeros" of an unsolvable model. That work is cited as Jensen and Guttmann, "in preparation". It gives no denominators, no observable and no pattern, and no publication of it was found. F23's exact denominator formula and its first-appearance index n = 2k − 2 are not stated there.
  - **The proof appears to be new.** Guttmann 2005 (S19) lists two-dimensional DP among the unsolved problems and conjectures, without computation, that it is not D-finite. Its list of proved cases (its Theorem 3, from Rechnitzer) is bond animals, bond trees, self-avoiding polygons and directed bond animals, with DP absent. Searches for a later proof found none.
  - **Attribution of the criterion.** S19 states it as a theorem of Bousquet-Mélou, the source S16 cites. S20 (§1) argues that if Σ aₙ(x) zⁿ over ℂ(x) is algebraic, D-finite or constructible differentiably algebraic (CDA), the poles of the aₙ lie in a finite set. For CDA series this holds: with f_i′ = P_i(z, f), the coefficient of z^(n+1) follows from the lower ones with division by n + 1 only, so every pole is a pole of a coefficient of some P_i or of an initial value. So F24 also excludes the CDA class. (Algebraic series are D-finite, so they are excluded already.) For D-finite series it fails: f = Σ zⁿ/(1 + nx) is D-finite, since (1 + xθ) f = 1/(1 − z) with θ = z d/dz, and it has a pole at x = −1/n for every n. The correct statement there is S16's, with finitely many accumulation points (F36).
  - **Method.** F24's removal of plain layers is Rechnitzer's "squashing" of duplicate columns (S19, §4). Its threshold n = 2k − 2 is the one found for bond animals and directed bond animals. What differs is the non-cancellation step: here a single signed extremal graph carries the pole, where Rechnitzer needed a functional-equation analysis of 2-animals.
  - **The 1996 letter (S21, read in full December 3, 2026)** adds nothing on DP. It lists DP as unsolved, says the method "is also applicable to … directed percolation [27]" (Guttmann and Jensen, "to be published"), and thanks Jensen for preliminary anisotropic DP results. So Jensen's computation dates from 1995. It was still "to be published" in 1996 and "in preparation" in 2000, and no publication has been found.
  - **A parallel worth citing.** For the Ising susceptibility, S21 ties the first appearance of 1 − t^(2k+1) to the first contribution of the (2k + 1)-particle term. F24's diamond plays the same role for DP: Ψ_k enters exactly with the first graph that has k strands. In the Ising case that link was an observation; here it is proved.
  - **No Ising-type inversion relation.** S20 and S21 obtain the Ising free energy from an inversion relation (H_n(1/x) = ±x^a H_n(x), seen as palindromic numerators) together with the x ↔ y symmetry. None of the DP numerators for n = 2–12 is palindromic or antipalindromic, and their coefficients change sign, unlike the Ising ones. So DP has no relation of that simple form, and the inversion route to an implicit solution is closed.
  - **Still open:** whether Jensen's H₁–H₂₃ ever appeared.
- The proof is new here. F36 rechecks it, including the use of S16 Theorem 5 for a series in q whose coefficients are rational in p. That recheck was also made by an AI model, so a second human reading is still missing.

## F25. When the denominator bound is attained: proved for even d, and a counting problem for odd d (M6)

**Question.** F24 proves that the multiplicity of Ψ_d in den Hₙ is at most n + 3 − 2d. It proves equality only at d = k, n = 2k − 2. F23's data show equality for every d and n ≤ 20. Does it hold in general?

**Theorem.** Let d ≥ 2, n ≥ 2d − 2 and L = n − 2d + 2. Then

  Hₙ(p) = T_{n,d}(p) + (terms in which Ψ_d has multiplicity at most n + 2 − 2d),

  T_{n,d}(p) = (−1)^(d−1) p^(d(d−1)) W_{d,L}(p) / ((1 − p^d)^(L+1) Π_{j<d} (1 − p^j)²).

Here W_{d,L}(p) = Σ (−1)^(rungs) p^(d·rungs + (d−1)·shifts), summed over the *plateau walks* defined below. So Ψ_d attains the bound n + 3 − 2d in Hₙ if and only if the integer N_d(L) = W_{d,L}(1) is nonzero.

*Plateau walks.* Put d particles on ℤ at positions 0, 1, …, d − 1, at most one per site. At each of L steps choose one particle. If its right-hand site is free, it hops there: a **shift**, weight +1. If that site is occupied, nothing moves: a **rung**, weight −1. N_d(L) is the total weight of the walks that end on an interval {s, …, s + d − 1}.

**Proof.** We use F24's notation: plain-free graphs G′, slices j_i, and a and b, the first and last slices with j_i ≥ d.
- *Only plateau graphs reach the bound.* Ψ_d comes only from slices with d | j_i. F24's count gives at most n + 3 − 2d of them, all in [a, b]. Equality forces a tight budget: d − 1 diagonal bonds before a, d − 1 after b, and exactly one in each of the L = b − a layers between. In those layers |Δj| ≤ 1 and j ≥ d. Since every one of the L + 1 slices must be divisible by d, and the multiples of d next to d (0 and 2d) cannot be reached in one step, every slice in [a, b] has width exactly d.
- *Rise and fall.* By F24, the tight rise from {0} gives V_a = {0, …, d − 1}. The tight fall ends at a single sink only from an interval, and from an interval it is unique.
- *Plateau layers.* A layer with one diagonal bond and j_t = j_{t+1} = d has s_t ≥ d − 1 straight bonds. With s_t = d, every strand continues and the diagonal c → c + 1 must land on an occupied column. That vertex then has two incoming bonds: a rung, weight p^d q, sign −1. With s_t = d − 1, one strand c leaves by its diagonal alone and c + 1 must be empty, or the width would drop: a shift, weight p^(d−1) q, sign +1. Strands cannot cross, so these are the particle moves above. V_b must be an interval.
- *Weights.* The rising layers contribute p^(1+⋯+(d−1)) qᵈ⁻¹. The falling layers contribute (−1)^(d−1) p^(1+⋯+(d−1)) qᵈ⁻¹. The 2(d − 1) slices of width below d give Π_{j<d}(1 − p^j)^(−2), and the L + 1 plateau slices give (1 − p^d)^(−(L+1)). Summing over plateau walks gives T_{n,d}. Every other G′ has at most n + 2 − 2d slices divisible by d.
- *At a primitive d-th root ζ.* A walk ending at {s, …, s + d − 1} moves each particle s times, so it has sd shifts. Its exponent d·rungs + (d − 1)sd is ≡ 0 (mod d), so W_{d,L}(ζ) = W_{d,L}(1) = N_d(L). The other factors of T are finite and nonzero at ζ. ∎

**Corollary (even d).** The shift count sd is even, so every plateau walk has sign (−1)^L. The walk made only of rungs has total weight (−(d − 1))^L, so |N_d(L)| ≥ (d − 1)^L > 0. **For every even d and every n ≥ 2d − 2, Ψ_d has exactly the multiplicity n + 3 − 2d in Hₙ.** For d = 2 the gap between the two particles performs a ±1 walk on ℕ with a loop of weight −1 at 0, so N₂(L) = (−1)^L C(L, ⌊L/2⌋).

**Odd d: reduced, not proved.** Here sd has the parity of s, so walks with an odd number of shift cycles carry the opposite sign, and the sum genuinely cancels ([results/analysis/aniso_walks.txt](results/analysis/aniso_walks.txt)):

| d | L checked | zeros | sign changes against (−1)^L | min \|N_d(L)\| / (d − 1)^L | largest 2-adic valuation |
| --- | --- | --- | --- | --- | --- |
| 3 | ≤ 300 | none | 149 | 0.0098 | 8 |
| 5 | ≤ 120 | none | 52 | 0.0013 | 8 |
| 7 | ≤ 60 | none | 12 | 0.0010 | 6 |
| 9 | ≤ 36 | none | 0 so far | 0.95 | 24 |

- N₃ runs 1, −2, 4, −7, 10, −9, −3, 31, −56, 5, 247, −675, …; N₅ ≈ (−4)^L until L ≈ 80, and then N₅/(−4)^L oscillates through 0.026 at L = 88.
- For every odd d the walks that leave the interval eventually outgrow the rung-only walk and N_d(L) oscillates in sign. No fixed-sign argument works, and neither does a 2-adic one, since the valuation is unbounded.
- Whether N_d(L) is ever exactly zero is a Skolem-type question for an explicit integer sequence. A zero at (d, L) would make the multiplicity fall short of the bound at n = 2d − 2 + L. Near misses such as d = 5, L = 88 (n = 96) lie far beyond any computed Hₙ. The conjecture is now this statement and nothing more.
- *Untested route.* The particle model looks integrable: the rung rule is the boundary condition P(…, y, y, …) = −P(…, y, y + 1, …), and its two-body factor −(1 + w₂)/(1 + w₁) factorises, which suggests a free-fermion (determinant) formula for N_d(L). This has not been checked.

**Numerical confirmation** ([analysis/aniso_multiplicity.py](analysis/aniso_multiplicity.py); [results/analysis/aniso_multiplicity18.txt](results/analysis/aniso_multiplicity18.txt)). For every n ≤ 18, every d ≥ 2 with L ≥ 0, and both 28-bit primes (162 pairs), Hₙ − T_{n,d} has Ψ_d with multiplicity strictly below the bound. Hₙ attains the bound exactly where N_d(L) ≠ 0, which is everywhere in range. This tests the explicit form of T_{n,d}, not just its leading coefficient. The run takes about 3 min on 10 workers.

**Verdict.** F23's denominator formula, den Hₙ = Π_{d ≤ ⌊n/2⌋+1} Ψ_d^(n+3−2d), is now proved for every even d. The case d = 1, the factor 1 − p, is outside this theorem and is proved in F36. For odd d ≥ 3 the formula is equivalent to N_d(L) ≠ 0, an explicit signed walk count. That count is nonzero wherever it has been computed, but it changes sign and comes close to zero, so the equality for odd d could fail at some large n. F24's non-D-finiteness theorem does not depend on any of this.

## F26. An exact formula for the plateau walk count, and why odd d oscillates (M6)

**Question.** F25 reduced the odd-d case of F23's denominator formula to N_d(L) ≠ 0. Is the walk model solvable, and does an exact form settle the sign?

**Exact formula** ([analysis/walk_formula.py](analysis/walk_formula.py); [results/analysis/walk_formula.txt](results/analysis/walk_formula.txt)):

  N_d(L) = Σ_{μ ⊢ L, ℓ(μ) ≤ d} (−1)^(L − d·μ_d) · f^μ · dim_GL(d−1)(μ₁ − μ_d, …, μ_{d−1} − μ_d),

where f^μ is the number of standard Young tableaux of shape μ and dim_GL(d−1) is the Weyl dimension. It equals the walk recursion for d ≤ 9 (L ≤ 16 for d ≤ 5, L ≤ 11 above).

*Derivation.* Each step is checked numerically, and F34 gives a complete proof of the formula.
1. **Bethe ansatz.** The rung rule is the free hopping equation with the boundary condition P(…, y, y, …) = −P(…, y, y + 1, …). Plane waves Σ_σ A_σ Π w_{σ(i)}^{x_i} satisfy it with A_σ = sgn σ Π_i (1 + w_{σ(i)})^(−i), since the two-body factor −(1 + w_b)/(1 + w_a) factorises. So the model is free fermions after a gauge transformation, and its propagator is P_L(x | y) = Σ_{k₁+⋯+k_d = L} (L; k) det[C(j − i, y_j + k_j − x_i)]. This matches the walk recursion for d = 2, 3 and L ≤ 7.
2. **SU(d).** Summing over the end interval imposes Π w_j = 1. Symmetrising turns the Vandermonde factor into |Δ|², and the Weyl integration formula gives N_d(L) = ∫_{SU(d)} (tr U)^L det(1 + U⁻¹)^(−(d−1)) dU, with the determinant expanded in powers of U⁻¹.
3. **Schur functions.** Expand (tr U)^L = Σ f^μ s_μ(U), and det(1 + U⁻¹)^(−(d−1)) by Cauchy's identity, Σ_λ (−1)^|λ| s_λ(1^(d−1)) s_λ(U⁻¹). By orthogonality on SU(d), μ pairs only with μ minus its full columns. That gives the formula.

**Consequences.**
- **Even d.** (−1)^(d·μ_d) = 1, so every term has sign (−1)^L. This is a second proof of F25's corollary. For d = 2 it gives N₂(L) = (−1)^L × (number of tableaux with at most two rows) = (−1)^L C(L, ⌊L/2⌋).
- **Odd d.** N_d(L) = (−1)^L Σ_μ (−1)^(μ_d) f^μ dim(μ̄). Shapes with an odd number of full columns enter with the opposite sign. This is the cancellation F25 saw, now as an explicit alternating sum.

**Asymptotics for odd d.** |tr U| reaches its maximum d only at the centre ω^k·I of SU(d), with ω = e^(2πi/d). For odd d the weight det(1 + U⁻¹)^(−(d−1)) is analytic there, so the Laplace method gives

  N_d(L) ~ K_d · L^(−(d²−1)/2) · d^L · S_d(L mod d),  S_d(r) = Σ_k ω^(kr) (1 + ω^(−k))^(−d(d−1)),

where K_d = d^(d²/2 − 1) (2π)^(−(d−1)/2) Π_{i<d} i! is the same for every central element. (Its value follows from ∫_{SU(d)} (tr U)^(dm) dU = f^(m^d), which has d equal central contributions, and Stirling's formula.)
- **S_d(r) is never zero, with a closed-form sign. This step is proved.** For odd d, d(d − 1) is even and (d − 1)k is even, so every term is real and positive up to the cosine: S_d(r) = Σ_k cos(2πkr/d) |2 cos(πk/d)|^(−d(d−1)). The pair k = (d ± 1)/2 contributes 2g·(−1)^r cos(πr/d), with g = (2 sin(π/2d))^(−d(d−1)) and |cos(πr/d)| ≥ sin(π/2d) ≥ 1/d. Every other term is at most g·2^(−d(d−1)) in size, because sin(3x)/sin x = 3 − 4 sin²x ≥ 2 for x ≤ π/6. There are d − 2 of them, and (d − 2)·2^(−d(d−1)) < 2/d. So sign S_d(r) = (−1)^r sign cos(πr/d). The check runs over odd d ≤ 101 (for example d = 3: + − −; d = 5: + − + + −).
- **Checked for d = 3.** N₃(L)·L⁴/3^L/S₃(L mod 3) = 15.47, 15.48 and 15.50 at L = 300–302, and 15.17, 15.18 and 15.18 at L = 600–602. Every residue class gives the same constant, and the signs follow (+, −, −) by L mod 3.
- **d = 5 converges slowly.** At L = 150–300 the signs do not yet follow S₅. From L = 400 on, all five residues carry S₅'s signs (+ − + + −), and the normalised ratios close in: 1.7–7.4 × 10⁹ at L = 400–404, then 2.0–2.5 × 10⁹ at L = 600–604 ([results/analysis/walk_formula_d5.txt](results/analysis/walk_formula_d5.txt)).

**Why the window is long, and where zeros could hide.** The weight is singular where U has an eigenvalue −1, and that set gets close to the maximum of |tr U|: about √5 ≈ 2.236 for d = 3 and about 4.76 for d = 5 (random search), against d − 1 = 2 and 4. In general the maximum there is |1 + (d − 1)e^(iπ/(d−1))| ≈ d − π²/(2d(d − 1)), with the other d − 1 eigenvalues equal (concavity of cos). Those regions give oscillating contributions growing like (d − O(1/d²))^L. They hold out against the central term d^L·L^(−(d²−1)/2) until L ≈ 60 for d = 3 but past L ≈ 400 for d = 5. The near-misses of F25 (d = 5, L = 88) lie in this window.

**Status.**
- *Proved:* the exact formula (F34); the even-d case a second time; S_d(r) ≠ 0 with its sign for every odd d.
- *Asymptotic, rigour not written:* for each odd d, N_d(L) ≠ 0 for all L ≥ L₀(d). This needs the Laplace step with error control around the singular set, where the weight is a distribution (poles of order d − 1 in each eigenvalue at −1) and has to be handled after shifting the contour to |v| > 1.
- *Open:* the finite window L < L₀(d) for each odd d ≥ 3, and an effective L₀(d). For d = 3 the asymptotic regime is reached by L ≈ 100 and N₃ is nonzero through L = 300 (F25), so an explicit error bound would close d = 3. For d ≥ 5 the window is long and grows with d. A uniform proof needs a different idea, or the conjecture is false at some large n.

## F27. d = 3: a recurrence for N₃(L), and what a full proof still needs (M6)

**Question.** Can the odd-d gap left by F26 be closed for d = 3, the first case?

**A recurrence** ([analysis/n3_recurrence.py](analysis/n3_recurrence.py); [results/analysis/n3_recurrence.json](results/analysis/n3_recurrence.json), [.txt](results/analysis/n3_recurrence.txt)). N₃(L) satisfies Σ_{i=0}^{6} P_i(L) N₃(L + i) = 0, with deg P_i ≤ 7 and integer coefficients:
- It was found by a nullspace search modulo a 62-bit prime and is unique up to scale. No recurrence of order below 6 exists within the searched degrees, and the order–degree trade-off is (6, 7), (7, 5), (8, 4), (10, 3).
- It holds exactly for every L ≤ 394, against the walk recursion. It is **guessed, not proved**.
- The leading coefficient is P₆(L) = −(L + 7)(L + 8)²(1820L⁴ + 32371L³ + 208742L² + 574569L + 566442), which has no root at L ≥ 0, so the recurrence determines N₃ from its first six values.
- Run forward exactly to L = 4000, every division is exact and **N₃(L) has no zero for L ≤ 4000**.

**Characteristic roots.** The characteristic polynomial is −1820 (x − 3)(x² + 3x + 9)(x² + 2x + 5)(x + 1), with roots:
- **3, 3ω, 3ω²**: the three central elements of SU(3), F26's d^L·S₃(L mod 3) term;
- **−1 ± 2i**, of modulus √5: exactly the maximum of |tr U| on the singular set (eigenvalue −1) that F26 found by random search. These are the oscillating terms that delay the asymptotics;
- **−1**: (−1)^L is an exact (hypergeometric) solution of the recurrence. It is the only hypergeometric solution with linear-factor certificates.

There is no root at d − 1 = 2, so the rung-only walks (−2)^L are absorbed into the other terms. Small moduli give no shortcut: no modulus below 288 avoids every N₃(L) with L ≤ 4000. The generating function is not algebraic of degree ≤ 8 in G. It is probably D-finite with logarithmic singularities at t = 1/(3ω^k), consistent with the integer exponent −4.

**Status for d = 3.** The structure is completely explained, but the proof is not closed. Two steps remain, and both are standard but need a computer-algebra system that is not installed here (SageMath with ore_algebra, or Mathematica with HolonomicFunctions):
1. **Certify the recurrence**, by creative telescoping on F26's double sum or on its SU(3) constant-term form.
2. **Effective asymptotics.** Use rigorous numerical analytic continuation of the D-finite generating function, as in Melczer–Mezzarobba's positivity method, or an explicit Levinson bound on the step-3 system, whose eigenvalues are 27 (three times), 11 ± 2i and −1. Either gives an explicit L₀ with N₃(L) ≠ 0 for L ≥ L₀. The check up to L₀ is then finite, and N₃ is already nonzero to L = 4000.

## F28. Proof for d = 3: N₃(L) ≠ 0 for every L (M6)

**Theorem.** N₃(L) ≠ 0 for every L ≥ 0. For L ≥ 200 its sign is +, −, − according to L mod 3. Hence, by F25, Ψ₃ has exactly the multiplicity n + 3 − 2·3 = n − 3 in den Hₙ for every n ≥ 4. Together with the even-d theorem of F25, F23's denominator formula is proved for d = 3 and for every even d. The open cases are odd d ≥ 5 (d = 1 is not covered by F25 and is proved in F36).

The proof is computer-assisted, with four steps.

1. **A boundary-free representation** (F27, proved in F34). N₃(L) = CT_w[R(w)·Λ(w)^L], with Λ = 1/w₀ + 1/w₁ + 1/w₂ and R = (w₁ − w₀)(w₂ − w₀)(w₂ − w₁) / ((1 + w₀)²(1 + w₁)·w₁w₂²·(1 − w₀w₁w₂)). So G(t) = Σ N₃(L)tᴸ = res_w[R / ((1 − tΛ)·w₀w₁w₂)].
2. **An ODE for G, by creative telescoping** ([analysis/n3_certify.sage](analysis/n3_certify.sage); ODE in [results/analysis/n3_ode.json](results/analysis/n3_ode.json)).
   - ore_algebra's `ideal.ct` eliminates w₀, w₁ and w₂ in turn (13 s, 113 s, 578 s), leaving one telescoper: an ODE of order 7 and degree 20 annihilating G.
   - *Rigour.* Every expansion lives in the field ℚ((w₂))((w₁))((w₀))((t)). Every nonzero polynomial is invertible there, the expansion of the integrand is the one that defines N₃, and the w_j⁻¹-coefficient of any ∂_{w_j}-derivative vanishes. So each telescoper annihilates the residue, with no boundary terms.
   - *Check.* The ODE annihilates the exact series to all 476 orders available from 480 exact terms.
3. **The order-6 recurrence of F27 is now a theorem** ([analysis/n3_rec_proof.sage](analysis/n3_rec_proof.sage)).
   - The ODE gives a recurrence of order 17, which equals Q·rec₆ exactly (right division with zero remainder), with Q of order 11.
   - Q's leading coefficient has integer roots only at −14 to −17. Since rec₆(N₃) vanishes for L ≤ 394, it vanishes identically.
   - rec₆'s own leading coefficient vanishes only at L = −7 and −8. So running it forward from exact values ([analysis/n3_forward.py](analysis/n3_forward.py)) gives exact N₃(L), nonzero for every L ≤ 3000.
4. **Rigorous asymptotics** ([analysis/n3_bound.sage](analysis/n3_bound.sage), [analysis/n3_lower_bound.py](analysis/n3_lower_bound.py); [results/analysis/n3_bound_11_200.txt](results/analysis/n3_bound_11_200.txt), [n3_lower_bound.txt](results/analysis/n3_lower_bound.txt)).
   - Melczer–Mezzarobba singularity analysis (ore_algebra `bound_coefficients`, order 11, 200-bit balls) gives, for n ≥ 200,

     N₃(n) ∈ Σ_ρ ρ^(−n) [Σ_{k=4}^{11} c_{ρ,k} n^(−k) + E_ρ log n · n^(−12)],  ρ ∈ {1/3, 1/(3ω), 1/(3ω²)},

     with c_{1/3,4} = 0.23259…, c_{1/(3ω),4} = 14.8858… (ratio 64, exactly S₃'s weights), and |E_ρ| ≤ 6.5 × 10¹⁶.
   - The singular points of the ODE inside |t| < 1/3 (t = 0, the degree-9 factor's roots at 0.0949 and 0.227) are declared analytic. This is justified because |N₃(L)| ≤ 3^L.
   - In exact rationals: |N₃(n)|·n⁴/3ⁿ ≥ |A_r| − (remainder), with |A₀| ≥ 30.004, |A₁| = |A₂| ≥ 14.653, and remainder ≤ 2.148 at n = 200. Every remainder term decreases in n, so this holds for all n ≥ 200.
   - Steps 3 and 4 overlap on 200 ≤ L ≤ 3000, and agree there: for example |N₃| n⁴/3ⁿ = 14.83, 14.74 and 30.12 at L = 1000, 2000 and 3000.

**What the proof rests on.** ore_algebra's creative telescoping and its rigorous singularity analysis. The ODE was checked against 476 exact terms, and F29 verifies it independently of the first two telescoping stages, by explicit residues and an exact certificate identity. That leaves `bound_coefficients` as the only unchecked ingredient. Local setup: SageMath 10.7 in WSL (Ubuntu 24.04), ore_algebra at commit a9bce94, with two exception-handling fixes needed under Sage 10.7 and Cython 3.0.12 ([analysis/ore_algebra_sage10.7.patch](analysis/ore_algebra_sage10.7.patch)).

**The rest of the structure.** The characteristic roots −1 ± 2i (F27) are singularities at |t| = 1/√5 ≈ 0.447. They and t = −1 contribute only to the error term. A further pair of points of the ODE at |t| ≈ 0.337, just outside the dominant circle, lies within the contour chosen by `bound_coefficients`. It inflates the error constants, but the order-11 expansion absorbs them by n = 200.

## F29. Independent check of the d = 3 ODE through explicit residues (M6)

**Question.** F28's ODE rests on ore_algebra's creative telescoping at three stages. Can it be checked without trusting the stage-1 and stage-2 telescoper ideals?

**Method** ([analysis/n3_residues.sage](analysis/n3_residues.sage), [analysis/n3_residue_h1_check.sage](analysis/n3_residue_h1_check.sage); [results/analysis/n3_residues.txt](results/analysis/n3_residues.txt)). In the field ℚ((w₂))((w₁))((w₀))((t)), each variable is infinitesimal relative to every power of the next. A residue in w_j is therefore the sum of the residues at the poles that tend to 0 as t → 0, and the intermediate functions can be written down.
- **H₁ = res_{w₀}H is rational.** H's only small w₀-pole is the root w₀ = t·w₁w₂/(w₁w₂ − t(w₁ + w₂)) of w₀w₁w₂(1 − tΛ). Its other poles, at w₀ = −1 and 1/(w₁w₂), are not small.
- **H₂ = res_{w₁}H₁ = A + B·s,** with s² = Δ = (w₂ − t)² − 4t²w₂³ and A, B ∈ ℚ(t, w₂). It has two contributions:
  - a double pole at the root of t·w₁w₂ − t·w₁ − t·w₂ + w₁w₂;
  - the one small root of the quadratic t·w₂²w₁² + (t − w₂)w₁ + t·w₂, which brings in s (the other root is ≈ 1/(t·w₂), large).
- **Cross-checks.** [tᴸ]H₁ = res_{w₀=0}[tᴸ]H and [tᴸ]H₂ = res_{w₁=0}[tᴸ]H₁ were confirmed exactly for L ≤ 6, by Laurent expansion independent of the residue formulas.
- **The proof step.** P(H₂) = ∂_{w₂}(C₃·H₂) holds exactly in ℚ(t, w₂)[s]/(s² − Δ). P is the order-7 telescoper and C₃ the stage-3 certificate. The operators are applied by hand-written differentiation, using s′ = s·Δ′/(2Δ), not by ore_algebra's operator arithmetic. The identity holds for both branches of s, so it holds in the field, and taking res_{w₂} gives **P(G) = 0**.

**Result.** The ODE of F28 is verified independently of the stage-1 and stage-2 ideals and their certificates. Only the final telescoper and certificate are used, and they are checked by an explicit identity. The d = 3 proof (F28) now depends on ore_algebra only through `bound_coefficients`, the rigorous singularity analysis for L ≥ 200.

## F30. d = 5: exact values, a guessed ODE, and non-vanishing given the ODE (M6)

**Question.** Does the d = 3 pipeline of F27–F28 (recurrence, ODE, creative telescoping, rigorous asymptotics) carry over to d = 5, the first open case?

**Fast exact values** ([analysis/walk_toeplitz.py](analysis/walk_toeplitz.py); [results/analysis/n5_values1500.json](results/analysis/n5_values1500.json)).
- F26's SU(d) integral is a sum of U(d) integrals with a factor det(U)^k. Heine's identity turns each into a d × d Toeplitz determinant of power series in x, giving the exponential generating function Σ N_d(L) x^L/L! = Σ_{k≤0} det[g_k(i − j)], with g_k(n) = Σ_e a_{k+e−n} x^e/e! and a_m = (−1)^m C(m + d − 2, d − 2).
- Only k ≤ 0 contributes: in the Schur expansion the k-th term needs a partition with d rows, and s_λ(1^(d−1)) kills it unless k = −μ_d. The script checks that the k = 1, 2 terms vanish.
- Everything runs modulo 62-bit primes, with CRT under the bound |N_d(L)| ≤ d^L. The result matches F26's Young-diagram formula for d ≤ 5 (L ≤ 24, and L ≤ 60 for d = 5) and F28's exact N₃ to L = 300.
- **N₅(L) exactly for L ≤ 1500** (59 primes, 10 min on 12 cores). No zeros.

**The constant-term form generalizes.** N_d(L) = CT_w[R_d Λ^L], with Λ = Σ_j 1/w_j and R_d = Π_{i<j}(w_j − w_i) / (Π_j (1 + w_j)^(d−1−j) w_j^j · (1 − Π_j w_j)). For d = 3 this is F28's R. It is checked against N_d(L) for d = 3 and 5, L ≤ 6.

**Recurrences** ([analysis/n5_guess.py](analysis/n5_guess.py), [analysis/n5_operators.py](analysis/n5_operators.py)). These are nullspace searches mod p on 1200 terms.
- There is no recurrence of order ≤ 14. The minimal order is 15, with degree 64, unique up to scale.
- The order–degree trade-off is (15, 64), (16, 37), (17, 28), (18, 23), (19, 20), (21, 17), (22, 16), (25, 14), (28, 13), (33, 12).
- The order-25, degree-14 recurrence was reconstructed exactly by multi-modular nullspaces and CRT (120 primes; coefficients up to 3321 bits; [results/analysis/n5_rec.json](results/analysis/n5_rec.json)). It holds on all 1476 rows.

**An ODE, guessed** ([results/analysis/n5_ode.json](results/analysis/n5_ode.json); structure in [analysis/n5_structure.sage](analysis/n5_structure.sage), [results/analysis/n5_structure.txt](results/analysis/n5_structure.txt)).
- G(t) = Σ N₅(L)t^L satisfies an ODE of **order 11 and degree 83**, with integer coefficients of at most 237 bits. Order 10 has none with degree ≤ 130.
- It has 1008 unknowns and holds on all 1490 equations from the 1501 exact terms, so 482 checks are to spare. It is **guessed, not proved**.
- Its leading coefficient factors as t^10 (t − 1)(3t + 1)(5t − 1)(625t⁴ + 125t³ + 25t² + 5t + 1)(13t² + 6t + 1)(19t² + 7t + 1)(257t⁴ + 4t³ + 6t² + 4t + 1) × (degree 58).
- **Dominant singularities:** t = ω^k/5, the five central elements of SU(5). Locally G has a (t − 1/5)^11 log(t − 1/5) term, which gives F26's n^(−12).
- **The singular set:** 257t⁴ + … corresponds to (x + 1)⁴ + 256 in x = 1/t. Its roots have modulus 4.7599, exactly the maximum of |tr U| on the singular set that F26 found numerically (≈ 4.76). The others are √13, √19, 3 and 1. This is the d = 5 version of F27's −1 ± 2i.
- **The degree-58 factor is apparent:** at each root checked, the local solutions are log-free power series with distinct nonnegative integer exponents. Eight of these points lie in the annulus 1/5 < |t| < 0.2101, one only 0.0037 from ω²/5.

**No zero to L = 10000** ([analysis/n5_forward.sage](analysis/n5_forward.sage); [results/analysis/n5_forward.txt](results/analysis/n5_forward.txt)).
- The ODE's recurrence has order 73. Its leading coefficient vanishes only at L = −79, −77, −76, …, −73, so it determines N₅ from 73 initial values.
- Run forward exactly, it reproduces all 1501 independent values and gives **N₅(L) ≠ 0 for every L ≤ 10000**.
- At L ≈ 10000 the signs are +, −, +, +, − by L mod 5, as S₅ predicts (F26). N₅·L¹²/5^L is still drifting slowly (3.17, 2.68, 2.54 × 10¹³ at L = 2000, 5000, 10000 for r = 0), because the corrections are large.

**Creative telescoping does not scale** ([analysis/n5_certify.sage](analysis/n5_certify.sage)). The same ore_algebra `ct` pipeline on R₅ (six variables) did not finish even the first stage (w₀) in 2 hours. For d = 3 that stage took 13 s. So the ODE stays a guess.

**Rigorous asymptotics, given the ODE** ([analysis/n5_bound.sage](analysis/n5_bound.sage), [analysis/n5_lower_bound.py](analysis/n5_lower_bound.py)). Melczer–Mezzarobba `bound_coefficients` needed four workarounds at this size:
- **The outer radius.** ore_algebra's rule [DMM, (11)] compares the degree-58 roots exactly in QQbar, which did not finish in hours. The same rule, evaluated numerically, gives rad = 0.20277197. It is passed explicitly.
- **The path to the hub.** The path from 0 to the hub at angle π runs exactly through the apparent point t = −0.0414 and fails. A local ore_algebra patch detours through a point off the ray ([analysis/ore_algebra_sage10.7.patch](analysis/ore_algebra_sage10.7.patch)). The detour stays inside |t| < 1/5, where G is analytic, so the value is unchanged.
- **The circle covering.** The circle passes 0.0017 from apparent points, so it needs half-side 1.7 × 10⁻⁴ (about 3700 rigorous evaluations, about 2.5 h). Coarser coverings are rejected for passing too close.
- **NaN on the circle.** At ordinary points the divide-and-conquer summation returns tiny nonzero log components, about ±10⁻¹⁷⁸. These meet log(0) on covering balls centred at a path vertex, and every circle value came out NaN. A second local patch switches the circle evaluations to ore_algebra's direct ("naive") summation, which is also faster here (0.75 s per square).
- The known-analytic points are those inside |t| < 1/5, justified by |N₅(L)| ≤ 5^L, plus the eight apparent points in the annulus.

- **The expansion.** For n ≥ 10000, the ODE gives N₅(n) = Σ_ρ ρ^(−n)[Σ_{k=12}^{16} c_{ρ,k} n^(−k) + E_ρ log n · n^(−17)], with ρ = ω^j/5 ([results/analysis/n5_bound_16_10000.txt](results/analysis/n5_bound_16_10000.txt), log in [n5_bound_log_16_10000.txt](results/analysis/n5_bound_log_16_10000.txt)).
  - The leading coefficients are c_{1/5,12} = 759.605…, c_{ω^(±1)/5,12} = 52654.4… and c_{ω^(±2)/5,12} = 1.20487… × 10¹³, in the proportions of S₅'s weights |2cos(πk/5)|^(−20).
  - The error constants are |E_ρ| ≤ 2.4 × 10²⁸ (the ω^(±2) pair).
  - The circle term is max |G − singular parts| ≤ 2.12 × 10¹⁶ on |t| = 0.20277. That contributes at most 3.8 × 10²³ to E_{1/5}. Every circle point is recorded in [n5_circle_16_10000.txt](results/analysis/n5_circle_16_10000.txt).
- **The lower bound.** In exact rationals and interval arithmetic ([results/analysis/n5_lower_bound.txt](results/analysis/n5_lower_bound.txt)), |N₅(n)|·n¹²/5ⁿ ≥ |A_r| − (remainder), with:
  - A₀ = 2.410 × 10¹³, A₁ = A₄ = −1.950 × 10¹³, A₂ = A₃ = 7.447 × 10¹²;
  - remainder ≤ 1.33 × 10¹² at n = 10000.
  - Every remainder term decreases in n, so this holds for **every n ≥ 10000**.
  - At n = 10000 the actual values (2.54, −2.06, 0.785, 0.785, −2.06 × 10¹³) lie within the remainder of A_r.

**Result.** **If the guessed order-11 ODE holds, then N₅(L) ≠ 0 for every L.** Exact values settle L ≤ 10000, independently of the ODE for L ≤ 1500, and the rigorous expansion settles L ≥ 10000. For L ≥ 10000 the signs are +, −, +, +, − by L mod 5. By F25, the ODE would then give F23's formula for d = 5: Ψ₅ has multiplicity exactly n − 7 in den Hₙ for every n ≥ 8.

**What is missing for a proof.** A certificate for the ODE. Creative telescoping in six variables is out of reach as run here. Possible routes:
- the explicit-residue approach of F29, carried two more stages;
- a reduction-based telescoper (Griffiths–Dwork or Lairez's periods algorithm) on R₅/(1 − tΛ);
- an a priori bound on the order and degree of G's minimal ODE. A constant term of a rational function in five variables is D-finite, and the 482 extra equations would then certify the guess.

The rigorous part also trusts ore_algebra's `bound_coefficients`, now with two local patches in its path handling.

## F31. d = 5: explicit residues reach stage 2, then the integral turns elliptic (M6)

**Question.** Can F29's explicit residues carry the d = 5 certificate past the stage where creative telescoping stalled (F30)?

**Stages 1 and 2 explicitly** ([analysis/n5_residues.sage](analysis/n5_residues.sage); [results/analysis/n5_residues.txt](results/analysis/n5_residues.txt)). These use the field K = ℚ((w₄))((w₃))((w₂))((w₁))((w₀))((t)). A root of a polynomial in w_j is small, and contributes to the residue, iff its t-adic valuation is positive; this is read off the Newton polygon.
- **H₁ = res_{w₀} H is rational.** There is one small simple pole, from 1 − tΛ.
- **H₂ = res_{w₁} H₁ = A + B·s,** with s² = Δ and A, B ∈ ℚ(t, w₂, w₃, w₄). There is no pole at w₁ = 0. The small poles are a 4-fold linear one, which gives a rational residue, and one small root of a quadratic, which brings in s.
- **Δ** is, up to sign, W²(1 − tΛ′)² − 4t²W³, with W = w₂w₃w₄ and Λ′ = 1/w₂ + 1/w₃ + 1/w₄. This is the exact analogue of F29's (w₂ − t)² − 4t²w₂³.
- **Size.** A has numerator/denominator total degree 51/61, and B has 27/41.
- **Checks.**
  - [tᴸ]H₂ = res_{w₁=0}[tᴸ]H₁ by independent Laurent expansion, for L ≤ 4.
  - The iterated residues of [tᴸ]H₂ in w₂, w₃, w₄ give N₅(L) = 1, −4, 16, −64 for L ≤ 3.

**Why explicit residues stop here.** As a polynomial in w₂, Δ is a cubic. Two of its roots are small: they split the small double root of W(1 − tΛ′) by about t^(5/2). The third root is large. So B·s, as a function of w₂, lives on an elliptic curve with a small vanishing cycle. Its w₂-residue is a period around that cycle, a D-finite but non-algebraic function of (t, w₃, w₄). So there is no algebraic stage-3 function and no field-extension degree to track. For d = 3 the same cubic sat at the last stage, where its period is G itself (F29).

**Telescoping the rest** ([analysis/n5_ct_H2.sage](analysis/n5_ct_H2.sage)).
- A and B·s are each hyperexponential in (t, w₂, w₃, w₄), since (B·s)′/(B·s) = B′/B + Δ′/(2Δ). So the LCLM of their telescopers would annihilate G.
- ore_algebra `ct` in w₂, run on each part, uncoupled its system but did not finish the first FGLM step ("next monomial: 1") in 2 h 49 min. It used 4–5 GB per part. Both runs were stopped.
- Removing two of the five integrations is therefore not enough with this tool.

**Result.** Stages 1–2 are now explicit and checked, which leaves a four-variable problem in place of six. The d = 5 ODE remains uncertified. The remaining routes are:
- a reduction-based telescoper (Griffiths–Dwork, or Lairez's periods algorithm) applied to B·s, which is a period of an elliptic fibration in (w₃, w₄);
- an a priori order/degree bound, which would let the 482 extra equations of F30 certify the guess.

## F32. d = 5: the a priori bound route is out of reach (M6)

**Question.** F30's guessed ODE P (order 11, degree 83) holds on 1490 equations, 482 more than its 1008 unknowns. Could an a priori bound on G's annihilators turn this into a proof?

**What a proof would need.** If some L with L(G) = 0 has order ≤ r and degree ≤ δ, then P(G) satisfies an operator M of order ≤ r derived from P and L. P(G) = O(t^1500) then forces P(G) = 0 only if 1500 exceeds every integer root of M's indicial polynomial at 0. So two bounds are needed: one on (r, δ), and one on those integer roots, which depends on coefficient heights and not only on order and degree.

**The general bounds** (Bostan–Lairez–Salvy 2013, for a/f^m integrated over n variables, with f of degree d in them). Telescopers have order ≤ dⁿ and degree O(e·d^(3n)).
- Here the squarefree denominator of H has w-degree d = 19: the five w_j, (1 + w_j) for j < 4, 1 − Πw, and Πw − t·e₄(w). The number of variables is n = 5.
- The order bound is 19⁵ ≈ 2.5 × 10⁶, and the degree bound is about 10¹⁹. Checking against these would take more than 10²⁵ terms, against 1501 now.
- Sharper bounds go through the geometry:
  - the holonomic rank is at most |χ| of the complement;
  - Fuchs' relation bounds the number of apparent singularities, given rigorous local exponents at every true singular point and at ∞.
- The second is exactly the hard part: the guessed P has 58 apparent points, and rigorous exponents would need a local monodromy computation for the integral at each point of the singular set.

**A structural fact found on the way** (immediate from F30's Toeplitz form). Write T_s(x) = Σ_{m≥0} (−1)^m C(m + 3, 3) x^(m+s)/(m + s)!. Then T_s′ = T_{s−1}, so each Toeplitz determinant is a Wronskian:

  Σ_L N₅(L) x^L/L! = Σ_{K≥0} W(T_K, T_{K+1}, …, T_{K+4})(x).

- For s ≤ 0, T_s = e^(−x)·Q_s(x) with Q_s a cubic.
- For s > 0, T_s = e^(−x)Q_s(x) minus its Taylor polynomial of degree < s, with Q_s still cubic and its coefficients (−1)^s times polynomials in s.
- So every term is a Wronskian of "exponential-polynomial tails". The identity was checked exactly against N₅(L) for L ≤ 16. This is a one-variable route to an annihilator of the EGF that avoids integration over five variables, but it is not yet worked out.

**Result.** No feasible a priori bound is available, so the d = 5 ODE stays uncertified: generic bounds overshoot the data by about 20 orders of magnitude, and the geometric refinements need the same local analysis that a proof would. The Wronskian form of the EGF is the most concrete remaining lead.

## F33. Proof for d = 5: the guessed ODE certified through the Wronskian form (M6)

**Theorem.** F30's guessed operator P_g (order 11, degree 83) annihilates G(t) = Σ N₅(L)tᴸ. With F30's analysis it follows that **N₅(L) ≠ 0 for every L ≥ 0**:
- exact values settle L ≤ 10000;
- rigorous singularity analysis settles L ≥ 10000, where the signs are +, −, +, +, − by L mod 5.

By F25, F23's denominator formula therefore holds for d = 5: Ψ₅ has multiplicity exactly n − 7 in den Hₙ for every n ≥ 8.

**Starting point.** The proof starts from F30's Toeplitz form of the EGF, which is F26's SU(5) integral after Heine's identity. In F32's Wronskian notation:

  E(x) = Σ N₅(L)x^L/L! = Σ_{K≥0} W_K(x), W_K = Wronskian(T_K, …, T_{K+4}).

This is the same footing as d = 3: F28 starts from F27's constant-term form, and F34 proves both forms.

**Step 1: W_K lives in a rank-6 module** ([analysis/n5_wronskian.sage](analysis/n5_wronskian.sage)).
- The coefficients of T_s satisfy a two-term recurrence for every e ≥ 0. Hence f = T_{K+4} satisfies x f″ + (x − K − 3) f′ − K f = 0.
- The neighbours are T_{K+3} = f′ and T_{K+5} = (x f′ + (x − K − 4) f)/(K + 1).
- So W_K = det[f^(4−i+j)] is a quintic form Σ_r c_r(K, x) f^r f′^(5−r).
- In the basis V_r = f^r f′^(5−r), both d/dx and K → K + 1 act by explicit 6 × 6 matrices. The shift matrix's only denominators are powers of K + 1.
- The quintic form matches the Wronskian of the series for K ≤ 3.
- Within this module, W_K satisfies an ODE of order 5 in x.

**Step 2: telescoping the K-sum** ([analysis/n5_wr_telescope.sage](analysis/n5_wr_telescope.sage); [results/analysis/n5_wr_telescope.txt](results/analysis/n5_wr_telescope.txt), [results/analysis/n5_egf_telescoper.json](results/analysis/n5_egf_telescoper.json)).
- **The equation.** We look for P = Σ p_i(x) D_x^i and u ∈ ℚ[K, x]⁶ with P W_K = (S_K − 1)(u·V). This is a linear system for p and the coefficients of u.
- **Order.** Modulo a prime, the smallest order is **15**, with a unique solution.
- **Exact solution.** The exact kernel came from 16 primes, using evaluation and interpolation in x. It was checked exactly over ℚ[x].
- **The identity.** u(K+1)M_S(K) − u(K) = Σ p_i(x) c_i(K, x) **holds exactly in ℚ(K, x)⁶**. [analysis/n5_wr_check.sage](analysis/n5_wr_check.sage) rechecks it from the JSON in 8 s.
- **No boundary terms.** u is a polynomial in K and x, and u(0, x) = 0.
  - Since V at index M is O(x^(5M+15)), the term (u·V)_{M+1} tends to 0 x-adically.
  - Summing over K from 0 to ∞ therefore gives **P(E) = 0**, with no boundary term.
- **What P is.** P has order 15 and, once the common factor x³¹ is divided out, degree 64 (the stored P, which goes with the polynomial u, has degree 95). That is the same (15, 64) as the minimal recurrence F30 found by guessing.
- **A tool failure.** ore_algebra's `ct`, run on the same (S_K, D_x) ideal, returned the telescoper 1 with certificate 1/4. That would put S_K in the ideal, which it is not, so that output was discarded.

**Step 3: from the EGF to P_g(G) = 0** ([analysis/n5_wr_ode.sage](analysis/n5_wr_ode.sage); [results/analysis/n5_ode_proof.txt](results/analysis/n5_ode_proof.txt)).
- **A recurrence for N₅.** [x^m]P(E) = 0 for every m ≥ 0 gives a recurrence for N₅ with shifts −64…5, valid for all m ≥ 0 when N₅(n) = 0 for n < 0. It holds on the exact values for m ≤ 1494.
- **An operator for G.** Summed against t^m, the recurrence gives L_G(G) = r, with r an explicit polynomial of degree 4. So L_G2 = (rD − r′)L_G (order 65, degree 137) annihilates G. Sanity check: L_G2(G) = O(t^399) on 400 terms.
- **The guessed ODE.** `annihilator_of_associate` gives an operator A (order 54, degree 3186) that annihilates P_g(G). The indicial polynomial of A at 0 has **no integer roots**. So A has no nonzero power-series solution, and the power series P_g(G) is 0. Independently, P_g(G) = O(t^1499) from the exact values.

**What the d = 5 proof rests on.**
- The Wronskian form of the EGF, proved in F34.
- Exact linear algebra and an exact identity check in ℚ(K, x). The telescoper and certificate are stored, and the identity is rechecked in seconds.
- ore_algebra's operator arithmetic, used for `annihilator_of_associate` and the indicial polynomial.
- ore_algebra's `bound_coefficients`, with F30's two local patches. As for d = 3, this is the main unchecked ingredient.

Creative telescoping over five integration variables, which stalled in F30–F31, is avoided entirely: the Wronskian form leaves one sum and one derivative.

## F34. The walk formulas proved in full (M6)

**Question.** The d = 3 proof (F28) starts from the constant-term form of N_d(L), and the d = 5 proof (F33) from the Toeplitz form. F26 derived both only in outline. Can the derivation be made complete?

**Yes, for every d.** The full proof is Proposition 4 of [paper/dp_paper.tex](paper/dp_paper.tex). In outline, with ψ_ij(y) = CT_w[w^(y−i) (1 + w)^(i−j) e^(z/w)]:
1. **Propagator.** Σ_L P_L(y) z^L/L! = det[ψ_ij(y_j)].
   - ∂_z ψ_ij(y) = ψ_ij(y − 1) gives the free hopping equation.
   - ψ_{i,j+1}(a) + ψ_{i,j+1}(a + 1) = ψ_ij(a) gives the rung rule, through two equal columns.
   - At z = 0 the entries are C(i − j, i − y). The first or last column vanishes unless y = (0, …, d − 1), where the matrix is unitriangular.
2. **Constant-term form.** Set y_j = s + j and sum over s ≥ 0.
3. **Toeplitz form.** Averaging over permutations of the variables turns det[ψ_ij(s + j)] and det[T_{s+j−i}] into the same symmetric constant term, for each s separately. No SU(d) integral or contour argument is needed.
4. **Young-diagram sum.** Cauchy's identity and Schur orthogonality.

**Check** ([analysis/walk_proof_check.py](analysis/walk_proof_check.py); [results/analysis/walk_proof_check.txt](results/analysis/walk_proof_check.txt)). Steps 1, 3 and 4 and the final counts agree exactly with brute-force walks for d = 2–5 (L ≤ 8, 7, 5, 5). That covers every ordered end configuration in a box, unreachable ones included. The boundary rule was tested for d = 2–4.

**What the d = 3 and d = 5 proofs still rest on.** Only computer algebra: ore_algebra's rigorous singularity analysis for both, and its operator arithmetic for d = 5. The Laplace asymptotics of F26 for general odd d remain heuristic and are not used.

## F35. Prior-art check of the paper (December 21, 2026)

**Question.** Does any published work anticipate, or change the framing of, what the paper claims?

**Verdict.** Nothing found anticipates the 220/190-term series, the direct wall series, the non-D-finiteness proof or the non-vanishing theorems. Several attributions and claims had to change, and the paper is corrected.

- **The denominator formula has a close precedent.** Rechnitzer (S16, eq. 9) observes (1 − x)ⁿ Π_{k ≤ ⌊n/2⌋+1} Ψ_k^(n−2k+3) for directed bond animals and calls a proof seemingly extremely difficult. F23's formula is the same without the factor (1 − x)ⁿ.
- **The walk is the TASEP at negative time.** Let H be the allowed hops, F the number of free particles and G = H − F the TASEP generator. The walk step is M = H − (d − F), and conjugation by (−1)^(Σ positions) turns it into −G − d. So the propagator of F34, step 1, is Schütz's 1997 determinant (S22, eq. 2.15) at t = −z. Checked exactly ([analysis/tasep_check.py](analysis/tasep_check.py); [results/analysis/tasep_check.txt](results/analysis/tasep_check.txt)). The paper now proves step 1 this way; the direct proof outlined in F34 remains valid.
- **Jensen had two of the three non-physical patterns.** S01 §4.3 finds site N half-integer and site pair A integer to 0.1%, and bond pair A apparently the same. New here: the precision, pair B in the bulk, and the diffusive reading.
- **Pair B next to a wall.** S02 §3.2 gives exponents 4.0(1), 2.98(5) and 2.00(5) for S, μ₀₁ and μ₀₂ (his sign convention) at 0.01005(10) ± 0.47495(15)i. So the wall exponents look like integers where the bulk ones are half-integers, and F20's position for bond B is not sharper than S02's.
- **τ₁ and the exact proposals.** S02 already rules against τ₁ = 1, with the caveat that it depends on four exponents. S01's values already exclude the S08 rationals and the golden-ratio β.
- **Sources of tools.** The path-union expansion is due to Arrowsmith and Essam 1977 (S12). The pole criterion is quoted by S16 from Bousquet-Mélou and Rechnitzer 2002 (S23).

**Still open.** The numerical values in Knežević 2016 and 2020 (N04, N05) have not been read; only abstracts were accessible. Jensen and Guttmann's anisotropic H₁–H₂₃ still appear to be unpublished.

## F36. Check of the proofs in F23–F35, and the missing case d = 1 (M6)

**Question.** Does every step of the F23–F35 proofs hold, and is every case of F23's denominator formula covered?

**Verdict.** No theorem changes. One case was missing. F23's formula includes the factor 1 − p, the case d = 1, but F25's reduction to N_d(L) needs d ≥ 2: every slice width is a multiple of 1, so plateau graphs are not singled out. F28 and the paper nevertheless listed only odd d ≥ 5 (then d ≥ 7) as open. The case is true, and is proved here. The other errors found are listed at the end and corrected in place.

**Theorem (d = 1).** For every n ≥ 0, 1 − p divides den Hₙ exactly n + 1 times.

**Proof.**
- *The leading coefficient.* In F24's sum, a graph G′ with E ≤ n layers has a pole of order E + 1 at p = 1. So the multiplicity is n + 1 exactly when

  c_n = lim_{p→1} (1 − p)^(n+1) Hₙ(p) = Σ_{G′: E = n} (−1)^{c(G′)} Π_{i=0}^{n} 1/j_i

  is nonzero. Here every layer has exactly one diagonal bond. The terms cancel: c_n = 1, 1, 1/2, 1/4, 1/12, 7/144, 1/432, 89/5184, −3727/311040, …, and c_n < 0 for n = 8, 10, …, 20. So positivity does not settle it.
- *One prime decides.* We have c₀ = c₁ = 1. For n ≥ 2 let ℓ be a prime with (n + 2)/3 ≤ ℓ ≤ (n + 2)/2, and put L = n + 2 − 2ℓ, so 0 ≤ L ≤ ℓ. Every slice has width at most n/2 + 1 < 2ℓ, so ℓ divides j_i only if j_i = ℓ. By F25 with d = ℓ, at most L + 1 slices have width ℓ, and the graphs with exactly L + 1 are the plateau graphs. These add up to (−1)^(ℓ−1) N_ℓ(L) / (ℓ^(L+1) ((ℓ − 1)!)²). Every other graph has at most ℓ^L in its denominator. Hence

  ℓ^(L+1) c_n ≡ (−1)^(ℓ−1) N_ℓ(L) / ((ℓ − 1)!)²  (mod ℓ).
- *N_ℓ(L) mod ℓ.* A plateau walk that ends on {s, …, s + ℓ − 1} has sℓ shifts. If L < ℓ then s = 0, only rungs occur, and N_ℓ(L) = (−(ℓ − 1))^L ≡ 1. If L = ℓ there is one more walk, in which every particle hops once, the rightmost first, so N_ℓ(ℓ) ≡ 2. Neither is 0 mod ℓ, unless ℓ = L = 2. So c_n ≠ 0, and ℓ divides its denominator exactly L + 1 times.
- *Such a prime exists.* For 4 ≤ n + 2 ≤ 87 one of 2, 3, 5, 7, 11, 17, 19 and 29 works (2 is needed only for n + 2 = 4 and 5, where L < 2). For n + 2 ≥ 75 there is a prime between x and 6x/5 for x = (n + 2)/3 ≥ 25 (J. Nagura, Proc. Japan Acad. 28 (1952) 177). ∎

So F23's formula is proved for d = 1, every even d, d = 3 and d = 5, and is open for odd d ≥ 7. (F38 has since proved d = 7, 9, 11, 13 and 15.)

**Checks** ([analysis/proof_recheck.py](analysis/proof_recheck.py), standard library only, 12 s; [results/analysis/proof_recheck.txt](results/analysis/proof_recheck.txt)).
- **d = 1.** c_n exactly for n ≤ 20, none zero. The congruence holds for all 22 pairs (n, ℓ) with n ≤ 20.
- **d = 3 without creative telescoping.** F33's method also proves F27's recurrence. An operator P of order 6 and degree 7 satisfies P W_K = U_{K+1} − U_K with U₀ = 0, exactly, and F27's operator is a left multiple of P. So F28 needs ore_algebra only for `bound_coefficients`.
- **d = 5.** The stored certificate of F33 satisfies its identity at 45 values of K, more than its K-degree of 40. Step 3 has a shorter route. Written on the EGF, F30's P_g is a left multiple of P, so P_g(G) = 0 follows from P(E) = 0 without the order-54 annihilator. This was checked at random points modulo 2⁶¹ − 1, so it confirms step 3 but is not a second proof.
- **Leading coefficients.** All eight printed by `bound_coefficients` (F28, F30) equal the closed form K_d |2 cos(πk/d)|^(−d(d−1)) of F26 to 12 digits.
- **Separate one-off code** (not kept) recomputed Hₙ for n ≤ 12 from the path-union sum, and compared pole orders and leading coefficients at the roots of unity of order d with T_{n,d} for n ≤ 10. It also confirmed N₅(L) ≠ 0 for L ≤ 10000 from the Wronskian sum modulo 2⁶¹ − 1, without the ODE.
- **The expansion of F24 without a citation.** Let b_e be the state of bond e. A site v at time t + 1 is wet if some in-bond e = (u_e, v) is open and u_e is wet, so 1[v wet] = Σ_{A ≠ ∅} (−1)^(|A|−1) Π_{e∈A} b_e 1[u_e wet], over sets A of in-bonds of v. Apply this to all sites of a slice at once, from the sink back to the origin. Repeated indicators merge, so every path-union graph appears exactly once, with sign Π_{v≠0} (−1)^(indeg(v)−1) = (−1)^(E−V+1). This proves the sign rule for any bond probabilities, without the Satyanarayana–Prabhakar theorem.
- **The criterion at the source.** It is Lemma 9 of S23, quoted as Theorem 5 in S16. Both state it for a series that is D-finite in the expansion variable, with coefficients rational in the other, which is how F24 uses it. The proof of Lemma 9 holds. S16's Theorem 6 and eq. 9 are quoted correctly in F23 and F35.
- **Not rechecked:** the error terms of `bound_coefficients`, including F30's claim that eight singular points near |t| = 1/5 are apparent. N₃(L) ≠ 0 for L ≥ 200 and N₅(L) ≠ 0 for L ≥ 10000 still rest on them. F29's stage-3 identity was not rerun either, because its certificate C₃ is not stored. H₁ and the poles that give H₂ were checked by hand, and the recurrence that F29 supports is proved above in another way.
- This recheck was made by Claude Opus 5.6. Most commits here are credited to Claude Opus 5.5, so a reading by another person or by a model of a different family is still worth having.

**Corrections made in place.**
- **The strip argument** (REVIEW §9 and §10.3, RESEARCH_PLAN goal 5 and M6, F9, F22). Poles of strip or ring functions that become dense say nothing about the full function. For example 1/(1 − x^w) agrees with the constant 1 through order w − 1, and its poles become dense on |x| = 1. S16 uses the coefficients of an expansion in a second variable, as F23 says.
- **F21.** The surd match (10 + √10)/12 is 1.0968565, as in exact_forms.json, not 1.0968418. Im λ is small at N and A, but at pair B it is about the size of the spreads. A ratio of two series carries the stronger of the two singular parts, not the weaker.
- **F24.** The finite-set statement attributed to S20 holds for algebraic and CDA series, but not for every D-finite series.
- **F26.** Step 3 uses Cauchy's identity, not the dual one. K_d has a closed form. The singular set comes within about π²/(2d²) of the maximum, not 1/d, so the window before the asymptotic regime is longer than stated.
- **F30.** The leading coefficient does not vanish at L = −78. **F32.** 1501 terms give P(G) = O(t^1500), and Q_s has coefficients (−1)^s times polynomials in s. **F33.** P has degree 64 only after x³¹ is divided out; paired with the polynomial u it has degree 95.

## F37. The anisotropic S(p, q) satisfies no algebraic differential equation (M6)

**Question.** F24 excludes linear differential equations. Do the same poles exclude nonlinear ones?

**Verdict.** Yes, for S and for every polynomially weighted moment. The theorem and proof were contributed by J. Fowler ([issue 5](https://github.com/bitflora/directed-percolation/issues/5), made with Claude Opus 5.6).

**Theorem 1 (criterion).** Let f(x, y) = Σ aₙ(x) yⁿ with every aₙ ∈ ℂ(x), and suppose P(y, f, f′, …, f⁽ʳ⁾) = 0 for a nonzero polynomial P(y, Y₀, …, Y_r) over ℂ(x), where ′ is ∂/∂y. Then the poles of all the aₙ together have only finitely many accumulation points in ℂ.

For linear P this is Lemma 9 of S23, which F24 uses.

**Proof.** Write K = ℂ(x).
1. *Choice of P.* Among the nonzero polynomials that vanish at f take r minimal, then the degree in Y_r minimal. Let s_i(y) = (∂P/∂Y_i)(y, f, …, f⁽ʳ⁾) ∈ K[[y]]. By minimality s_r ≠ 0.
2. *A recurrence.* Let v_i be the order of s_i in y, σ_i its leading coefficient, e = min(v_i − i) over s_i ≠ 0, and I the set of i that attain it. Put A(n) = Σ_{i∈I} σ_i n(n − 1)⋯(n − i + 1), a nonzero polynomial in n over K, because its terms have different degrees in n. With uₙ = Σ_{j<n} a_j yʲ and w = f − uₙ, Taylor expansion at f gives P(y, uₙ, uₙ′, …) = −Σ s_i w⁽ⁱ⁾ + O(y^(2n−2r)). For n > 2r + e the error does not reach y^(n+e), so

  A(n) aₙ = −[y^(n+e)] P(y, uₙ, uₙ′, …),

  and the right side is a polynomial in a₀, …, aₙ₋₁ and the coefficients of P.
3. *Poles.* Take n₀ ≥ 2r + e with A(n) ≠ 0 in K for all n > n₀. By induction every pole of every aₙ lies in a finite set Z (the poles of the coefficients of P, of the σ_i and of a₀, …, a_{n₀}) or is a zero of A(m) for some m > n₀.
4. *Accumulation.* Let J = max I, x₀ ∉ Z and σ_J(x₀) ≠ 0. Near x₀ the term σ_J m^J dominates, so A(m) has no zero there for m ≥ m₁. The finitely many remaining A(m) have finitely many zeros. So every accumulation point lies in the finite set Z ∪ {σ_J = 0}. ∎

**Theorem 2.** S(p, q) satisfies no nontrivial algebraic differential equation in q over ℂ(p), and none in p over ℂ(q). The same holds for M_w(p, q) = Σ_{c,t} w(c, t) C(c, t; p, q) with any nonzero polynomial weight w, where C is the probability that site c is wet at time t.

**Proof.** By F24, [q^(2k−2)] S has a pole at every primitive k-th root of unity. For all k together these are dense on |p| = 1, so Theorem 1 applies. For p use S(p, q) = S(q, p).

For M_w, c is the number of diagonal bonds on any path to the sink, so plain layers change only t. Summing over them gives products of Σ_ℓ ℓ^β p^(jℓ), one for each slice of width j. A graph with no slice of width divisible by k still has no pole at a primitive k-th root of unity. The diamond has c = k − 1. For all but finitely many k, w(k − 1, t) is a nonzero polynomial in t, of degree β say, and the slice of width k then gives a pole of order β + 1: the coefficient of the top power of ℓ is a nonzero constant times Π 1/(1 − ζ^j) over the other slices. For p, the reflection C(c, t; p, q) = C(t − c, t; q, p) replaces w(c, t) by w(t − c, t). ∎

**What it adds.**
- The excluded class contains the D-finite, algebraic and CDA functions of F24, and also their quotients and compositions, elliptic functions, modular forms and theta functions.
- It settles F24's remark on μ₀₁, μ₀₂ and μ₂₀ (w = t, t² and (2c − t)²).
- Theorem 1 applies equally to directed bond animals, where S16 finds dense poles in the same way.

**Scope and caveats.**
- The isotropic S(p) = S(p, p) is still open, for the reason given in F24. For it F22's bounded search remains the only information on polynomial equations. Nothing is said about S(p₀, q) at one fixed number p₀.
- *Checked here* ([analysis/dalg_check.py](analysis/dalg_check.py), [results/analysis/dalg_check.txt](results/analysis/dalg_check.txt)): every step of both proofs, by reading. The recurrence of step 2 holds exactly on two nonlinear equations with x-dependent coefficients, at two values of x and 35–36 values of n each. For six weights w, including those of all four moments, the pole order of [q^(2k−2)] M_w at the k-th roots of unity is β + 1 for k = 2, 3, 4, computed from the cluster process without the path-union expansion.
- That reading was also made by an AI model, so a human reading is still missing.
- *Prior art:* the issue reports a short search that found no published version of Theorem 1. This was not a systematic review.

## F38. N_d(L) ≠ 0 for every L when d = 3, 5, …, 15, and for all large L for every odd d (M6)

**Question.** F26 left its Laplace step open, and F28 and F30–F33 settle only d = 3 and d = 5, through ODEs. Can the step be proved with explicit constants?

**Verdict.** Yes, for every odd d, and a modular computation closes d ≤ 15. The theorem and proof, with the cases d ≤ 11, were contributed by J. Fowler ([issue 6](https://github.com/bitflora/directed-percolation/issues/6), made with Claude Opus 5.6). The cases d = 13 and 15 use the same proof and were computed here on December 31, 2026.

**Theorem.** Let d ≥ 3 be odd and K_d = d^(d²/2 − 1) (2π)^(−(d−1)/2) Π_{i<d} i!.
1. N_d(L) = K_d L^(−(d²−1)/2) d^L (S_d(L mod d) + o(1)), with F26's S_d. So for L ≥ L₀(d), N_d(L) ≠ 0 with sign (−1)^L sign cos(πL/d).
2. L₀(3) = 500, L₀(5) = 3500, L₀(7) = 20000, L₀(9) = 80000, L₀(11) = 230000, L₀(13) = 550000 and L₀(15) = 1250000 are enough.
3. N_d(L) ≠ 0 for every L ≥ 0 when d = 3, 5, 7, 9, 11, 13 or 15.

**Consequences.**
- By F25, Ψ_d has multiplicity exactly n + 3 − 2d in den Hₙ for every n ≥ 2d − 2, for 2 ≤ d ≤ 16 and every even d. With d = 1 (F36), F23's formula is a theorem for all n ≤ 31, since d = 17 enters at n = 32.
- For each odd d ≥ 17 the formula can fail for at most finitely many n. The window L < L₀(d) is open.
- d = 3 and d = 5 no longer depend on an ODE, creative telescoping or `bound_coefficients`.

**Proof.** Notation: m = d − 1 (even), D = d² − 1, a = π/(2d), κ = (d − 1)/2, ω = e^(2πi/d). 𝕋 is the torus Σθ_j = 0 in (ℝ/2πℤ)^d with Haar probability measure, and ⟨·⟩ is its average. S(θ) = Σ e^(−iθ_j) and Δ²(θ) = Π_{i<j} |e^(iθ_i) − e^(iθ_j)|².

*1. An integral.* By the symmetrised form in the proof of the paper's Proposition 4(3), N_d(L) = Σ_{s≥0} (1/d!) CT_w[Λ^L V(w) V(1/w) Π_j w_j^s (1 + w_j)^(−m)]. The same constant term is 0 for s < 0 (in the Schur expansion λ has at most d − 1 rows) and for s > L/d (degree). Put w_j = ρe^(iθ_j) with ρ < 1. The sum over s is then a finite Fourier series in Σθ_j, evaluated at 0, so

N_d(L) = lim_{ρ→1⁻} (1/d!) ⟨S^L Δ² Π_j (1 + ρe^(iθ_j))^(−m)⟩.

*2. Moving the contour.* Fix 0 < a₁ < b < b₂ < π/d and 0 < ε < 1. Let χ be 1 for |θ − π| ≤ a₁, 0 for |θ − π| ≥ b, and cos² (π(|θ − π| − a₁)/(2(b − a₁))) between, so |χ′| ≤ σ := π/(2(b − a₁)). Put τ_j = ε(χ(θ_j) − (1/d)Σ_i χ(θ_i)), so Στ_j = 0, and z = θ + iτ(θ). The integrand is holomorphic in z where ρe^(iz_j) ≠ −1. The homotopy θ + iuτ, 0 ≤ u ≤ 1, never meets that set: it would need θ_j = π, and there τ_j ≥ 0, so |ρe^(iz_j)| ≤ ρ < 1. By Stokes the integral does not change. On the new cycle the factors are bounded away from 0 uniformly in ρ (step 4), so ρ → 1 gives

N_d(L) = (1/d!) ⟨S(z)^L Δ²(z) Π_j (1 + e^(iz_j))^(−m) det(∂z/∂θ)⟩,  Δ²(z) = Π_{i<j} (e^(iz_i) − e^(iz_j))(e^(−iz_i) − e^(−iz_j)).

*3. Central regions.* Let r = π/d − b, and let R_k be the set θ_j = 2πk/d + x_j with Σx_j = 0 and max|x_j| ≤ r. The R_k are disjoint, and χ = 0 on all their coordinates, so z = θ there. Since m is even and Σx_j = 0, the weight is W_k(x) = Π_j |2 cos(πk/d + x_j/2)|^(−m) > 0. Hence, with x-integrals for Haar measure,

N_d(L) = Σ_{k mod d} ω^(−kL) m_k + Rem,  m_k = (1/d!) ∫ S(x)^L Δ²(x) W_k(x) dx over max|x_j| ≤ r.

*4. Outside.* Let n be the number of j with |θ_j − π| < b, and n₂ ≥ n the number with |θ_j − π| < b₂. Since d is odd and Σθ_j = 0, n₂ < d. For 1 ≤ n < d and 0 < x < π/d let δ_n(x) = d − |n + (d − n)e^(iβ)| with β = (π − dx)/(d − n).

Claim: outside the R_k, d − |S(θ)| ≥ min(1, δ_{max(n,1)}(b)), and also ≥ min(1, δ_{n₂}(b₂)) if n₂ ≥ 1.

Write θ_j = φ + ψ_j with |S| = Σ cos ψ_j. If some cos ψ_j < 0, then |S| ≤ d − 1. Otherwise all |ψ_j| ≤ π/2, where cos is concave. So if U is the mean of ψ_j over some set of n indices and W the mean over the others, |S| ≤ n cos U + (d − n) cos W ≤ |n + (d − n)e^(i(W−U))|. For the n indices near π, let ū be the mean of θ_j − π, so |ū| < b. Then Σθ_j = 0 gives (d − n)(W − U) ≡ π − dū (mod 2π), so |W − U| ≥ β. The same holds for n₂ and b₂. If n = 0, Σθ_j = 0 gives φ + mean(ψ) = 2πk/d for some k. As θ is not in R_k, some ψ_j differs from the mean by more than r, hence from the mean of the others by more than rd/(d − 1), which is β for n = 1.

On the cycle z(θ) with n ≥ 1:
- |S(z)| ≤ d − (1 − ε)(d − |S(θ)|) + ½e^ε ε² max_{k≤n} k(d − k)/d. (With S(z) = |S(z)|e^(−iφ) and c_j = cos(θ_j − φ), use e^τ c ≤ (1 + τ + ½τ²e^ε)c for c ≥ 0, e^τ c ≤ (1 + τ)c for c < 0, Στ_j c_j = −Στ_j(1 − c_j), and convexity in χ for Στ_j².)
- |1 + e^(iz_j)| ≥ η_n := min(1 − e^(−ε(1−n/d)), 2e^(−ε/2) sin(a₁/2)) for the n indices near π, ≥ 2 sin(b/2) for the next n₂ − n, and ≥ 2 sin(b₂/2) for the rest.
- |Δ²(z)| ≤ (sinh dε / sinh ε)^d by Hadamard's inequality, and |det(∂z/∂θ)| ≤ (1 + εσ)^n, because the perturbation has rank ≤ n.

For n = 0 we have z = θ and Δ² ≤ d^d. The maximum over 0 ≤ n ≤ n₂ < d of the product of these bounds bounds d!·|Rem|.

*5. The dominant centres.* The function log|sin(a − x/2)/cos(πk/d + x/2)| is concave for |x| ≤ r, because |cos(πk/d + x/2)| ≥ sin(a − x/2) there. As Σx_j = 0, W_k/W_κ ≤ q_k := (sin a/|cos(πk/d)|)^(md) on the whole region. So |m_k| ≤ q_k M with M = (1/d!) ∫ |S|^L Δ² W_κ dx, and q := Σ_{k≠κ,κ+1} q_k ≤ (d − 2)2^(−d(d−1)) by F26. Also m_{κ+1} is the complex conjugate of m_κ.

*6. The phase of m_κ.* Let Q = Σx_j², P₃ = Σx_j³, V = Π_{i<j}(x_i − x_j), α = arg S(x), and let ν be the positive measure |S|^L Δ² W_κ dx. Fix Q₁ ≤ Q₂ with Q₂(d − 1)/d ≤ r².
- Since Σx_j = 0, |α| ≤ |Σ sin x_j|/Σ cos x_j ≤ (|P₃|/6 + Q^(5/2)/120)/(d − Q/2).
- *Upper bounds.* Δ² ≤ V². If all |x_i − x_j| ≤ 2y, then |S|/d ≤ exp(−(sin y/y)² Q/(2d)). If all |x_j| ≤ u, then W_κ(x) ≤ W_κ(0) e^(g(u)Q), where h(x) = −m log(sin(a − x/2)/sin a) is convex and g(u) = (h(u) − h′(0)u)/u².
- *Lower bounds for Q ≤ Q₁.* |S|/d ≥ exp(−Q/(2d(1 − Q₁/d))), Δ² ≥ V² e^(−c_s dQ/2) with c_s = −log(sin y₁/y₁)/y₁² and y₁ = (Q₁/2)^(1/2), and W_κ(x) ≥ W_κ(0).
- *Gaussian integrals.* V² e^(−cQ) on Σx_j = 0 is the eigenvalue density of a traceless GUE matrix. So its integral in x₁, …, x_{d−1} is Z(c) = (2c)^(−D/2) (2π)^((d−1)/2) Π_{j≤d} j!/√d, 2cQ has the χ²_D distribution, and P₃² has mean C₃/(2c)³ with C₃ = 3(d² − 1)(d² − 4)/d (from E (tr X³)² = 12d³ + 3d for the full GUE, after splitting off the trace).

Put c₊ = L/(2d(1 − Q₁/d)) + c_s d/2. For Q ≤ Q₂ use c_in = L(sin y₂/y₂)²/(2d) − g((Q₂(d−1)/d)^(1/2)) with y₂ = (Q₂/2)^(1/2). On the whole region use c_out = L(sin r/r)²/(2d) − g(r). Let T(x) = e^(−(x − D/2)) (2x/D)^(D/2) ≥ P(χ²_D > 2x) for x > D/2, Pr = 1 − T(LQ₁/(2d)), and t = 1/20. Then, with M_in the part of M from Q ≤ Q₂,

- M_in ≥ (d^L/d!) (2π)^(−(d−1)) (2 sin a)^(−md) Z(c₊) Pr,
- the ν-mean of L²α² over Q ≤ Q₂ is at most p := (L/(d − Q₂/2))² (c₊/c_in)^(D/2) Pr⁻¹ [(1 + t) C₃/(36(2c_in)³) + (1 + 1/t) (D/2)(D/2 + 1)⋯(D/2 + 4)/(14400 c_in⁵)],
- the rest of M is at most o·M_in, with o := (c₊/c_out)^(D/2) T(c_out Q₂)/Pr.

So Re m_κ ≥ M_in(1 − p/2 − o) and |Im m_κ| ≤ M_in(√p + o), and |arg m_κ| ≤ φ := arctan((√p + o)/(1 − p/2 − o)).

*7. Conclusion.* ω^(−κL) = (−1)^L e^(iπL/d), and πL/d is at distance at least a from every zero of cos, because 2L − d is odd. So N_d(L) ≠ 0, with the stated sign, whenever φ < a and

(∗)  2(1 − p/2 − o) sin(a − φ) > (1 + o)q + |Rem|/M_in.

Take Q₁ = k₁/L and Q₂ = k₂/L. Then p, o and φ decrease in L, and the bound for |Rem|/M_in decreases once L exceeds D/2 divided by the smallest relative gap 1 − |S(z)|/d. So if (∗) holds at L₀ it holds for all L ≥ L₀. Fix ε small enough that the gaps in step 4 are positive. As L → ∞, p → 0 and |Rem|/M_in → 0, and o can be made as small as we like by the choice of k₁ and k₂. Since 2 sin a ≥ 2/d > q, (∗) holds for large L for every odd d. The same two-sided bounds for each m_k give m_k ~ (1/d!)(2π)^(−(d−1)) d^L W_k(0) Z(L/(2d)), which is part 1.

For part 2 use b = 0.08π/d, a₁ = 0.4b, ε = 0.3b, b₂ = 0.45π/d, k₁ = 2.4d(d² − 1) and k₂ = 1.8k₁:

| d | L₀ | p | o | φ/a | \|Rem\|/M_in ≤ | left of (∗) | right of (∗) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 500 | 0.0146 | 0.19 | 0.70 | 4 × 10⁻³⁷ | 0.249 | 0.019 |
| 5 | 3500 | 0.0342 | 1 × 10⁻⁶ | 0.59 | 2 × 10⁻¹² | 0.251 | 9 × 10⁻⁹ |
| 7 | 20000 | 0.0249 | 1 × 10⁻¹⁵ | 0.71 | 3 × 10⁻¹⁴ | 0.130 | 3 × 10⁻¹⁴ |
| 9 | 80000 | 0.0167 | 3 × 10⁻²⁸ | 0.74 | 6 × 10⁻³¹ | 0.089 | 6 × 10⁻³¹ |
| 11 | 230000 | 0.0137 | 5 × 10⁻⁴⁴ | 0.82 | 5 × 10⁻⁴³ | 0.051 | 5 × 10⁻⁴³ |
| 13 | 550000 | 0.0119 | 6 × 10⁻⁶³ | 0.91 | 1 × 10⁻⁵⁴ | 0.023 | 1 × 10⁻⁵⁴ |
| 15 | 1250000 | 0.0090 | 2 × 10⁻⁸⁵ | 0.91 | 3 × 10⁻¹¹⁵ | 0.019 | 3 × 10⁻⁹⁹ |

The margins are far larger than any rounding error. The table is printed by [analysis/nd_bound.py](analysis/nd_bound.py); for d ≤ 11 the issue reports the same numbers from a second implementation in 50-digit arithmetic. For d = 11, 13 and 15 the same formulas were evaluated here with 50 digits and agree.

*8. The finite check* ([analysis/nd_mod.rs](analysis/nd_mod.rs)). For L < L₀(d) it is enough that N_d(L) ≢ 0 modulo one prime. Proposition 4(3) in Wronskian form gives all residues up to Lmax in about Lmax²/(2d) steps. Modulo 2⁶¹ − 1, no residue is 0 for L ≤ 4000 (d = 3), 10000 (d = 5), 20000 (d = 7), 80000 (d = 9), 230000 (d = 11), 550000 (d = 13) and 1250000 (d = 15). The d = 15 run takes 43 minutes on 24 threads. ∎

**Checks made here** ([analysis/nd_check.py](analysis/nd_check.py); [results/analysis/nd_nonzero.txt](results/analysis/nd_nonzero.txt)).
- Every step was read. One point the text leaves implicit in step 4: the angles near π have a common lift, because they lie within 2b₂ < 2π/3 of each other while the ψ_j span at most π.
- The inequalities of steps 4–6 were tested at 100,000 random points of the torus and 100,000 of a central region for each odd d from 3 to 15, many placed at region edges. None fails (smallest slacks are zero to rounding, where equality is attained).
- The finite check was reimplemented in Rust; the issue's C program was not run. Its residues agree with the stored exact N₃ (L ≤ 500) and N₅ (L ≤ 1500), and with Toeplitz determinants, which use no Wronskian or interpolation, for d = 7 (L ≤ 400), 9 (L ≤ 300), 11 (L ≤ 120), 13 (L ≤ 130) and 15 (L ≤ 120).
- The program's summation was reordered into cache-sized blocks before the d = 15 run. The d = 13 run used the earlier version; the new one gives the same residues for d = 13 to L = 200000 and repeats the results for d ≤ 11.
- *Not checked:* the issue's quadrature tests of steps 2 and 6 were not repeated. This check was also made by an AI model, so a human reading is still missing.

## F39. Two fixes to the approximant code, and their effect on the results

Both bugs were found by J. Fowler with codex. Neither changes a quoted estimate.

**Defect filter** ([issue 8](https://github.com/bitflora/directed-percolation/issues/8), fixed by J. Fowler in [PR 9](https://github.com/bitflora/directed-percolation/pull/9)). `da.analyse_one` dropped every zero of Q_K within 10⁻⁸ of the selected one, not just the selected one. A distinct zero that close never reached the filter in `da.ensemble`, so a defective approximant could pass. The selected zero is now removed by index.

[analysis/defect_audit.py](analysis/defect_audit.py) applies the filter with and without the cutoff to every approximant of the unbiased ensembles ([results/analysis/defect_audit.txt](results/analysis/defect_audit.txt)):

| Series | Terms | Approximants | Kept | Decisions changed | Smallest distance from x_c to another zero |
| --- | --- | --- | --- | --- | --- |
| bond (S, μ₀₁, μ₀₂, μ₂₀, R1, R2) | 220 | 2184 | 716 | 0 | 1.2 × 10⁻⁶ |
| site (same six) | 190 | 2411 | 1104 | 0 | 1.3 × 10⁻⁵ |
| wall (T, S, R_t, R_x) | 130 | 1606 | 1381 | 0 | 6.2 × 10⁻⁴ |

The closest pair is over 100 times wider than the old cutoff. The recomputed counts, medians and spreads of the bond ensembles equal the stored 220-term gate rows exactly. Biased estimates do not use this filter, and `nonphys_exponents.py` (F21) has its own check without a cutoff.

**Locator support** ([issue 7](https://github.com/bitflora/directed-percolation/issues/7), fixed by E. McKee in [PR 10](https://github.com/bitflora/directed-percolation/pull/10)). `nonphys.py locate` counted zeros, not approximants, so an approximant with two zeros in a cluster voted twice: μ₀₁ had 108% support for pair B. An order repeated in `--K` was also counted twice. Each approximant now votes once per cluster, with its zero nearest the center, and repeated orders are dropped.

The six bond220_nonphys_loc_*.json files were regenerated from the 220-term ensembles. R1 is new: F18 counted it among the six series, but its file had not been stored. Before the change, the old code reproduced the other five exactly. Only pairs A and B change:

| Series | Pair | Support before | Support now |
| --- | --- | --- | --- |
| S | B | 0.939 | 0.918 |
| μ₀₁ | B | 1.083 | 1.000 |
| μ₂₀ | A | 0.920 | 0.910 |
| R1 | B | 0.758 | 0.747 |
| R2 | A | 0.854 | 0.849 |
| R2 | B | 0.814 | 0.797 |

No cluster crosses the 30% cutoff. The largest shift of a center is 1.4 × 10⁻⁵ (S, pair B), well inside its spread of 2 × 10⁻⁴. The positions and spreads in F18's table and in the paper stand.

**Not checked:** the defect filter at shorter lengths, and in the fixed-pair and conformal runs of F18. (F40 has since rerun the conformal fits, and the fixed-pair fits at 220 terms.)

## F40. The conformal fits of F18, and a precision fix to the approximant code

**Question.** F18 found that no approximant of R2 or μ₂₀ survives the map z = x/(1 + bx). Is that the map or the code?

**Verdict.** The code. With it fixed, 2–169 approximants per series and K survive at 220 terms, and they agree with the unmapped fits. No quoted estimate changes.

**Two failures in `da.py`.**
- *The solve.* At 400 bits the ball-arithmetic solve failed for all 117 sampled fits with b = 2. An approximant that 400 bits do not determine is now solved again at 1200 bits.
- *The zeros.* They came from `np.roots` in double precision, which misplaces zeros of these ill-conditioned polynomials. The critical zero was then missed, or landed more than 10⁻⁶ from its refined position and was rejected. This alone emptied the b = 1 ensembles. All zeros of Q_K are now isolated in ball arithmetic.

Three regression tests in [analysis/test_accuracy.py](analysis/test_accuracy.py) cover this. Ensembles can also run in parallel (`DA_WORKERS`), with identical results. The conformal rerun took 13 min; its results are in F18.

**Effect on the other results.** The unmapped fits use the same code, so they were repeated and compared with the stored files:

| Results | Terms | Effect |
| --- | --- | --- |
| bond, unbiased (S, μ₀₁, μ₀₂, μ₂₀, R1, R2) | 206, 211, 216, 220 | None at 206 and 211. At 216 and 220, 11 more fits survive in S, μ₀₂ and μ₂₀. γ at 220 terms goes from 2.2777323 to 2.2777324; μ₀₂, which is not used, moves by up to 6 × 10⁻⁶ |
| site, unbiased (same six) | 166, 174, 182, 190 | None |
| wall, unbiased (T, S, R_t, R_x) | 120, 125, 130 | None |
| R3 = μ₂₀/S, unbiased | 200, 211, 220 | None |
| fixed pairs (R2, μ₂₀) | 220 | Two more μ₂₀ fits; medians move by at most 8 × 10⁻¹² in x_c and 2 × 10⁻⁸ in the exponent |
| zero positions (`locate`, all six) | 220 | Pairs A and B now appear in every approximant of every series (before: 75–100%), and C in 85–100% (before: 69–100%) |

- **The non-physical pairs are firmer than F18 and F39 say.** The missing votes were misplaced double-precision zeros. The positions in F18's table and the paper stand within their spreads. The six bond220_nonphys_loc_*.json files were regenerated, so the support fractions in F39 are superseded.

- The bond gate files at 216 and 220 terms and the gate report were regenerated.
- *Not repeated:* fixed-pair fits below 220 terms, and unbiased fits at the lengths before F18 and F19. `nonphys_exponents.py` (F21) had its own copy of the old root finding; F41 fixes and reruns it. Biased estimates find no zeros, so they are unaffected.

## F41. The F21 exponents with the precision fix

**Question.** F21's script had its own copy of the root finding that F40 corrected. Do its exponents hold, above all the half-integers at pair B?

**Verdict.** Yes. Every exact value stands, now on many more approximants. Some error bars change.

**The fix** ([analysis/nonphys_exponents.py](analysis/nonphys_exponents.py)). The zeros now come from `da._all_roots`. An approximant, or a single point of it, that 400 bits do not resolve is tried again at 1200 bits. The last Newton step is carried as an error ball, and an exponent is kept only if its ball radius is below 10⁻¹⁰. At the real point N the zero must itself be real. Three tests use √(1 − x + x²), whose exponent is known exactly. The rerun covers every series and length of F21 and took 8 min on 20 processes.

**How many approximants resolve each pair** (over the six series; K = 2 has 154 approximants, K = 3 has 249, or 246 for R1 and R2):

| Pair | Lattice, terms | K = 2 before → now | K = 3 before → now |
| --- | --- | --- | --- |
| A | site, 190 | 21–83 → 153–154 | 244–249 → 244–249 |
| A | bond, 220 | 0 → 154 | 93–186 → 246–249 |
| B | site, 190 | 49–107 → 154 | 246–249 → 246–249 |
| B | bond, 220 | 0 → 154 | 65–152 → 246–249 |

**What changed.**
- *Site.* At K = 3, pairs A and B are identical to before, and N keeps its medians to 2 × 10⁻⁷. The K = 2 values, which rested on 1–107 approximants, now rest on 90–154. They agree with K = 3 to 4 × 10⁻⁶ at N and 8 × 10⁻⁴ at pair A.
- *Bond pair B.* At 220 terms K = 3 gives −6.5(3), −5.6(2), −4.54(7) and −5.5(3) for S, μ₀₁, μ₀₂ and μ₂₀, and K = 2 independently gives −6.6(2), −5.6(2), −4.5(2) and −5.7(9). F21 had to quote μ₀₁ and μ₀₂ at 200 terms. The half-integers hold within one spread.
- *Bond pair A.* μ₀₂ moves from −0.997(5) to −0.999(5), closer to −1. The old position error, 1 × 10⁻⁶, was too small: it came from the 37% of approximants that had survived. It is now −0.226096(3) ± 0.439912(3)i.
- *Bond point N.* The spreads grow by up to 4×, because the approximants that had been lost scatter more. S = +0.074(3) is still 24 spreads from a logarithm, but μ₀₂ = 2.026(4) is only 6 spreads from 2, not 26.
- *Pair C* is still unresolved, now with every approximant counted on the bond lattice.
- On the site lattice, R2 shows a few zeros near −0.4506 (15 of 154 at K = 2, 2 of 246 at K = 3). They are too few to mean anything, and they are not the point N.
