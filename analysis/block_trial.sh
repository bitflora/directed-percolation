#!/bin/bash
# Block 8 vs block 16 trial for spilled bond runs (2026-11-26). One fresh prime
# at n = 185 per block size, same prime, shards and threads as bond200, run one
# after the other so they don't compete for the disk. Compare "seconds",
# "disk I/O GiB" and "heap peak MiB" on the final "done:" lines of the logs.
cd "$(dirname "$0")/.."
N=${N:-185}
for B in 8 16; do
    rm -rf spill/trial_b$B
    results/dpenum_v18_u32.exe -n $N --bond --threads 12 --shards 768 --block $B --primes 1 \
        --spill spill/trial_b$B -v -o results/runs/trial${N}_b$B.jsonl > results/logs/trial${N}_b$B.log 2>&1
    echo "block $B exit $?: $(grep '^done:' results/logs/trial${N}_b$B.log)"
    rm -rf spill/trial_b$B
done
