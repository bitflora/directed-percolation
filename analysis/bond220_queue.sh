#!/bin/bash
# Bond series to order 220, all four moments, 31-bit residues (u32 build),
# out of core, dpenum v18, 12 threads.
#
# Primes: the largest coefficient (mu02) grows about 0.93 bits per term
# (179/185/192 bits for S/mu01/mu02 at 200), so about 211 bits at 220. Seven
# 31-bit primes (217 bits, signed) would leave only ~5 bits of margin, so
# eight carry it and a ninth verifies.
#
# Block 16, from the n = 185 trial (analysis/block_trial.sh, 2026-11-26; same
# prime, 768 shards, identical residues):
#   block  8: 1349 s, 714 GiB disk I/O, heap peak  667 MiB, peak shard  27 MiB
#   block 16: 1108 s, 400 GiB disk I/O, heap peak 1630 MiB, peak shard 129 MiB
# i.e. 18% faster and 44% less disk traffic, but block 16's peak shard is ~13x
# the average shard, so the heap grows faster with layer size.
#
# Shards: the peak layer is projected at about 26 GB x 2^(20/8) = 146 GB,
# 20x the n = 185 layer. Scaling the trial's heap by layer/shards, 1024 shards
# would put the heap near 24 GB (too close to 32 GB RAM); 2048 give an
# average shard of ~70 MiB and a projected heap near 12 GB. Watch "heap peak
# MiB" in results/logs/bond220.log during the first prime.
#
# Pause: create $SPILL/PAUSE; the run stops at the next phase boundary.
# Resume, after a pause, kill or reboot: run this script again. Finished
# primes are skipped and the current prime continues from its checkpoint.
cd "$(dirname "$0")/.."
SPILL=${SPILL:-spill/bond220}  # inside the repo (gitignored)
BLOCK=${BLOCK:-16}
log() { echo "[$(date '+%F %T')] $*" >> results/logs/queue.log; }
log "start bond220 (v18, u32, all moments, 9 primes, 12 threads, block $BLOCK, spill $SPILL)"
results/dpenum_v18_u32.exe -n 220 --bond --threads 12 --shards 2048 --block $BLOCK --primes 9 \
    --spill "$SPILL" -v -o results/runs/bond220.jsonl >> results/logs/bond220.log 2>&1
code=$?
if [ $code -eq 3 ]; then log "bond220 paused"; else log "bond220 done (exit $code)"; fi
