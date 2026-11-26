# dpenum: low-density series for 1+1 directed percolation

`dpenum` computes the moment series S, μ₀₁, μ₀₂ and μ₂₀ of the pair connectedness for bond or site directed percolation on the directed square lattice, modulo 62-bit primes. [`../analysis/crt.py`](../analysis/crt.py) combines the per-prime outputs into exact integers.

## Build and run

```
cargo build --release
target/release/dpenum -n 100 --bond --primes 3 -o out.jsonl      # 3 primes, one after another
target/release/dpenum -n 100 --site --first-prime 3 --primes 1   # just the 4th prime
python ../analysis/crt.py out.jsonl -o series.json               # exact series, checked with a spare prime
```

CRT output is refused if the spare-prime check fails. `--allow-unverified`
permits exploratory output with `verified: false`; the analysis commands also
require `--allow-unverified` to consume such data. Requested analysis orders
must fit the available coefficients. Unbiased differential approximants use
interval Newton root certification and require 30-digit precision in both
the critical point and exponent.

Options:

| Option | Meaning |
| --- | --- |
| `-n N` | Series order |
| `--bond` / `--site` | Model (bond is the default) |
| `--primes k`, `--first-prime i` | Run k primes starting at index i, from the largest primes below 2^62 |
| `--threads T` | T = 1 uses streaming steps that free each source shard once it is processed. T > 1 (default 4) runs sharded parallel blocks. Under heavy CPU contention T = 1 is faster. |
| `--park` | Single-thread mode only. Each state waits in the table of the next column that changes it, so untouched states are never copied. Half the column steps and about 11% faster, but about 46% more peak memory (n = 120). Use it when time, not memory, binds. |
| `--block K` | Parallel mode only: steps per synchronization (default 8). A block of K column steps touches only K + 1 key bits, so states are sharded by the other bits and each thread runs the block independently. With `--spill`, each block is one full read and write of the layer, so a larger K means proportionally less disk traffic. A prime resumed from a checkpoint keeps the block size it was started with, so K can change between the primes of a queue. |
| `--spill DIR` | Out of core, as `dpwall --spill` (see the dpwall section below). Every phase (a block of steps, or a row end) reads its input one shard at a time and splits its output by the next phase's grouping into the next generation. Once a generation exceeds `--spill-above MiB` (default 256), later generations go to disk in DIR. The next row's first block is grouped by the widest possible first block, which is exact because a coarser grouping is still exact. Pause with a file `DIR/PAUSE`; resume by rerunning the command. A checkpoint after every disk phase means a kill loses at most one phase, and primes already in the output are skipped. `--shards` defaults to 64 here. Not with `--park`. |
| (spill cost) | u32, bond, all moments, one prime, 4 threads, with another 6-thread job running. n = 150: in memory 700 MiB peak working set and 726 s; spilled 359 MiB and 673 s. n = 171 spilled: 509 MiB, 55 min, largest layer 2.6 GB on disk, 226 GiB of disk traffic. All three outputs are exact. |
| `--shards S` | Number of shards (default threads × 8, or 64 for one thread or with `--spill`) |
| (parallel memory) | Since v14, each parallel block first moves the old layer into per-target pieces, freeing every source shard once split and every piece once stepped. The old and new layers are therefore never both held in full: at n = 150, all moments, u16, 6 threads, the peak working set fell from 694 to 491 MiB, with identical output. Freed heap memory is returned to Windows after every block (`DP_NO_TRIM=1` disables this). |
| `--no-x` | Store only M₀; outputs S, μ₀₁ and μ₀₂, using a third of the memory |
| `--no-mirror` | Disable the mirror reduction (testing) |
| `--loose` | Disable order pruning (testing only) |
| `-v` | Per-row progress: state count, estimated table peak, measured heap peak (counting allocator), time |

Each prime's line is appended to the output file as soon as it finishes, so independent primes can run in separate processes and be combined afterwards.

Build variants:
- `cargo build --release` stores residues modulo 62-bit primes in u64.
- `cargo build --release --features u32` stores 31-bit residues in u32. That is 42% less memory per run, at the cost of twice as many primes. Prefer it when memory binds.
- `cargo build --release --features u16` stores 15-bit residues in u16, as Jensen 1999 did. It uses the least memory and needs four times the primes of u64, so use it when memory is the only constraint.
- Memory at n = 110, single prime:

| Build | All moments | `--no-x` |
| --- | --- | --- |
| u64 | 41.6 MiB | 18.1 MiB |
| u32 | 23.9 MiB | 12.2 MiB |
| u16 | 15.1 MiB | 9.3 MiB |

Diagnostic environment variables:
- `DP_SLACK=1`: window slack against the bound.
- `DP_NOSIGN=1`: count graphs without signs.
- `DP_CHEAP_LO=1`: the rejected cheap lower bound.
- `DP_NO_TRIM=1`: do not return freed heap memory to the OS after each block.
- `DP_PROFILE=1`: collect detailed step/bound counters and timings. Counters
  are accumulated per worker and merged when it finishes; `-v` alone only
  reports progress and memory, without per-state profiling overhead.

`analysis/peakmem.ps1 <exe> <args>` runs the engine and reports its peak working set, sampled every 100 ms. The heap peak printed by `-v` excludes heap fragmentation; the working set includes it.

With `DP_PROFILE=1`, a profile is printed for each prime: step-loop time,
finish time, identity copies, bound calls and time in the bound.

## Algorithm

The engine follows Jensen 1999's non-nodal path-union transfer matrix:
- C(x,t) is a sum over unions of directed paths with weight (−1)^(number of vertices with two incoming bonds) p^(bonds), or p^(sites) for site percolation.
- The boundary moves one site at a time, so each step rewrites two bits.
- Non-nodal graphs are kept by deleting single-vertex rows.
- The full series come from S = 1/(1 − S_N) and Jensen's eqs. 7–9.

The update rules were re-derived from scratch. They agree with the parts of Jensen's eq. 12 that survived text extraction.

Changes relative to 1999:

1. **Translation reduction.** States are cluster shapes, normalized to start at column 0 at each row end. Absolute position is carried as three moment polynomials M_k = Σ_o o^k P, which is exactly what x² needs. Translates share one entry.
2. **Mirror reduction.** A shape and its mirror are stored once, with weight 1/2 for symmetric shapes. Moments transform as M₁ → L M₀ − M₁ and M₂ → L² M₀ − 2L M₁ + M₂, with L = t − width.
3. **Interval-cover bounds** (`bound` in `src/main.rs`).
   - Every vertex has an ancestor d rows back and a descendant d rows ahead, within d columns.
   - So the minimum number of windows of length d covering the occupied columns bounds the vertex count of those rows.
   - Summing gives a lower bound `lo` on the bonds (sites) already placed, and a lower bound on those still needed. Partially processed columns are treated as fuzzy intervals.
   - Each state stores only coefficients `lo..hi`, and a state with lo > hi is dropped. Tightening `lo` alone cuts the state count by 4.6× at n = 100.
   - **Two-pass steps** (`step_batch`, the default with threads or `--spill`; `--no-batch` for the one-pass `step_one`). Pass 1 inserts every target as a pending entry, then all new windows are computed in one batch, then pass 2 adds coefficients. A target's `lo` is the least (source `lo` + degree shift) over its sources. Source windows are trimmed to their nonzero range, so this is a valid lower bound and never below the interval cover, which then only has to compute `hi`. `DP_KEY_LO=1` restores the cover's `lo` for comparison.
   - Keys below 2^63 take a 64-bit copy of the cover code (`bound_fast`, about 2.25× faster than u128, identical results).
   - Measured on bond n = 200 from the row-26 checkpoint to the end of row 27 (6 threads, 768 shards): 321–341 s before, 303 s with the 64-bit bound, 285 s with two-pass steps. The state counts are identical.
   - `--gpu` (build with `--features gpu`, CUDA and nvcc) computes the batches on the GPU. On the laptop GPU it gains no more than the run-to-run noise, because CPU work slows while the GPU runs.
   - Tools: `--features prof` prints per-stage thread time and `prof-fine` adds per-call timers (which inflate totals by about 25%). `DP_DUMP_BOUND=FILE` (with batching) samples bound inputs, and `--bench-bound FILE` replays them to check `bound_fast` against `bound_inner` and time both.
4. **No hashing for unique targets.** Targets that only one source can produce are appended without hashing, and identity steps reuse the source's window.
5. **Exact zeros and trimming.** All-zero states (exact cancellations) are dropped, and every window is trimmed to its nonzero range after each step. A target that only one source produces inherits the source's exact lower end.
6. **Mask-based bounds.** The interval covers run on 128-bit masks, a few bit operations per window.
7. **62-bit primes** (or 31-bit with `--features u32`). One run carries 62 bits; Jensen 1999 stored 16-bit residues and needed up to 12 primes.

The state count still grows as 2^(n/8), the same rate as Jensen's algorithm; the reductions only lower the prefactor.

## Tests

[`../analysis/m0_ground_truth.py`](../analysis/m0_ground_truth.py) computes the series three independent ways, in exact integers:
- inclusion–exclusion over sets of paths (t ≤ 4), which checks the sign rule;
- the Domany–Kinzel probability transfer matrix;
- a direct row-by-row path-union sum, with and without the non-nodal reduction.

It writes fixtures (`m0_order12.json`, `m0_order15.json`). `crt.py --check` compares engine output against them.

Further checks used during development:
- tight pruning agrees exactly with `--loose` at n = 36–40;
- mirror and no-mirror runs agree, and 1 and 4 threads agree;
- u32 (31-bit) and u64 (62-bit) runs agree modulo 2^31 − 1;
- the order-50 series is an exact prefix of the order-70 series.

Run the Rust regression tests with `cargo test`, and the analysis accuracy
regressions from the repository root with
`python -m unittest discover -s analysis -p 'test_*.py'` (requires numpy and python-flint).
The Python suite builds default, u32, u16 and u32/wide engines and compares
all returned coefficients to the exact fixtures across execution modes.
It also checks biased-DA estimates, matched equations and direct-solve fallbacks.
Critical-point grids share one ball-arithmetic solve per degree assignment;
singular or insufficiently precise updates use the original direct solver.

## dpwall: the wall series

`src/wall.rs` builds a second binary, `dpwall`, for bond DP next to an impenetrable wall (sites with x < 0 removed, source at x = 0; Essam et al. 1996, Jensen 1999 II). It computes, modulo primes:

- T = Σ_{t≥1} P(t), the mean cluster length, where P(t) is the probability that the cluster reaches row t (exponent τ₁);
- S, Σ x C, Σ x² C, Σ t C and Σ t² C (exponents γ₁ + k ν⊥ and γ₁ + k ν∥).

```
cargo build --release --bin dpwall
target/release/dpwall -n 110 --threads 6 --block 6 --primes 3 -v -o wall110.jsonl
python ../analysis/crt.py wall110.jsonl -o wall110.json
```

**Method.** The path-union expansion, as in the bulk engine, but every state is kept: P(t) is the sum over row-t states B of (−1)^(|B|−1) times the weight of B (inclusion–exclusion over the wet sites of row t), so paths never have to merge again and the bulk engine's collapse pruning does not apply. The wall also removes translation invariance, so there is no nodal or translation reduction. Pruning is by order only: a state on the boundary between rows t and t + 1 with k occupied sites has weight O(p^(t+k−1)), and each pending occupied parent still needs a bond.

**Sweep.** One parent at a time. Step j changes only two adjacent key bits (the pending child and parent j), so a step maps groups of at most four states to themselves. Blocks of steps run in parallel on shards keyed by the untouched bits, as in the bulk engine. Targets whose pending-child bit is clear have a single source and are appended without hashing (about 1.4× faster).

**Cost** (v1: u64 residues, u128 keys, 6 threads, one prime): order 67 in 4.5 s, 80 in 45 s, 90 in 135 s, 100 in about 10 min with 8 M states and 0.6 GB, 110 in 37 min with 28 M states and 2.2 GB. States grow by about 1.14 per order and time by about 1.16.

**Memory (v2).** Tighter order bounds cannot shrink the state count: a wall state contributes to P(t) on every row, so no future bonds are owed, and a state whose weight vanishes below order n + 1 is already dropped when its window is trimmed. The savings come from bytes per state instead:
- Keys are u64 (row t uses bits up to t/2 + 3, so n ≤ 121).
- Layer tables are read only in order, so they keep no per-state arena offsets (`Table::drop_offsets`, `Table::iter`).
- Per-state overhead falls from 22 to 10 bytes. Coefficients (about 8 per state at the peak) dominate the rest, so the 31-bit build (`--features u32`) roughly halves the total.

At order 100 (8.0 M states): v1 u64 about 616 MiB, v2 u64 525 MiB, v2 u32 298 MiB (and 239 s against 393 s, from the halved memory traffic). Order 120 with v2 u32 is projected at about 4 GB and needs five 31-bit primes ([analysis/wall120_queue.sh](../analysis/wall120_queue.sh)).

**Why not swap.** Each block reads the whole layer once and writes a new one, a cyclic scan. Under paging that is the worst case: the least recently used page is the next one needed, faults are small and synchronous, and Windows wastes time compressing incompressible residues.

**Spilling to disk (`--spill DIR`).** Each block reads its input one target shard at a time, runs its steps, and splits the output by the next block's shard grouping straight into the next generation ([src/spill.rs](src/spill.rs)). Once a generation exceeds `--spill-above` MiB (default 256), every later generation is written to disk as one file per shard, appended in chunks. Smaller early generations stay in memory through the same code path, so the early rows create no files. Each spilled block is one sequential read and one sequential write of the layer.
- **Pause and resume.** After every block whose output is on disk, a checkpoint is written: `dpwall-n<N>-p<prime>.ckpt` in the spill directory, holding the series so far, the next block, and the generation's shard counts. Only then is the input generation deleted.
  - To pause, create a file `PAUSE` in the spill directory. The run stops at the next block boundary with exit code 3.
  - A kill, crash or reboot loses at most the block in progress.
  - To resume, rerun the same command. Primes already in the output file are skipped, the current prime continues from its checkpoint, and an old `PAUSE` file is removed at start.
  - Resumed output is identical: tested with a pause and with a hard kill at order 80.
- Generation directories are named by order, prime and block (`dpwall-n<N>-p<prime>-g<block>`). Runs with different orders or primes can share a spill root; two runs of the same order and prime must not.
- Memory holds only the shards in flight, about threads × 2 × layer ÷ shards. `--shards` defaults to 64 in spill mode; raise it for large layers. Every shard costs one file create and delete per block, so very many shards make small layers slow.
- **Read-ahead and write-behind** (both engines).
  - Two threads read the input shards ahead of the workers, in the order the workers take them, at most one shard per worker thread ahead (`DP_PREFETCH=N` sets the number of reader threads; 0 turns read-ahead off).
  - Workers serialize each chunk straight into its shard's pending buffer. Two writer threads write full 256 KiB buffers through a bounded queue.
  - Extra memory: about threads shards plus shards × 256 KiB of buffers.
  - Bond n = 200 from the row-26 checkpoint to the end of row 27 (768 shards), alternating builds on an idle machine: 271 → 269 s and 288 → 275 s, about 3% faster.
  - Worker time spent waiting for reads fell from 191 to 65 thread-s, and time in file writes from 92 to 8. Most of the remaining cost is copying, which the extra threads now do on the same six cores.
  - The file format is unchanged, so earlier checkpoints resume.
- **Narrow keys** (both engines, u128 keys only). A chunk whose keys all have a zero high word stores them as u64 and sets the top bit of its key count. Every key in the sampled bond n = 200 shards fit in 43 bits.
  - Keys are about 10–15% of a spill file. The rest is coefficients, which are uniform residues mod p and do not compress (zstd -1 on a whole file saves only 9–12%, nearly all of it from the keys). Narrow keys save about half the key bytes for no measurable CPU cost.
  - Bond n = 90 spilled from row 0: 0.14 → 0.13 GiB of disk traffic, with output identical to v17.
  - Files without the flag read as before, so v17 checkpoints resume (tested by killing v17 mid-run and resuming with the new build).
  - Layer sizes and disk I/O in the logs count the bytes actually written, so they read lower than v17's for the same layer.
- Disk needs about two layers' worth of space: the input generation is kept until its block is checkpointed.
- The bulk engine has the same mode: `dpenum --spill DIR` (see Build and run).
- Beyond n = 121 the keys no longer fit in u64: build with `--features wide` (u128 keys, 8 more bytes per state). Features combine, for example `--features u32,wide`.
- Order 100, u32, 4 threads, one prime, on a busy machine: in memory, peak working set 600 MiB and 695 s; spilled above 32 MiB, peak working set 155 MiB, 761 s (+9.5%) and 32 GiB of disk traffic. The outputs are identical. All-disk and `wide` runs reproduce wall110 exactly at order 80.

```
cargo build --release --bin dpwall --features u32,wide --target-dir target_u32_wide
target_u32_wide/release/dpwall -n 130 --threads 6 --spill ../spill/wall130 --shards 256 --primes 6 -v -o wall130.jsonl
```

**Tests.** `analysis/wall_ground_truth.py N --check` computes the same series by the exact Domany–Kinzel transfer matrix and by the path-union expansion in Python, and compares both with Table 1 of Essam et al. (1996). The engine reproduces the fixture `analysis/wall_order30.json` and every entry of that table to order 67 (`analysis/egjt96_wall_table.txt`; `analysis/check_wall_table.py` does the comparison).
