#!/bin/bash
# Bond series to order 200, all four moments, 31-bit residues (u32 build),
# out of core. Binary v17: two-pass steps and faster bounds (7e755f5, ~1.15x
# over v15) plus spill read-ahead and write-behind (cd981fc, ~3%); resumes
# v15 checkpoints. The largest coefficients (mu02) reach about 193 bits, so seven
# primes carry them and an eighth verifies. 768 shards keep each shard in
# flight near 90 MiB at the projected 32 GB peak layer. 12 threads.
#
# Binary v18 (2026-11-26): narrow keys in spill files (about 7% less disk
# traffic). Reads v17 spill files and checkpoints.
#
# Block 16 trial (2026-11-26). Primes started by v17 ran with --block 8.
# With --block 16, each row has about half as many phases, so about half the
# disk traffic, at the cost of larger shards in flight. A prime resumed from a
# checkpoint keeps the block it started with, so the prime in progress at the
# switch finishes on block 8 and later primes use block 16.
# DECIDE after the first block-16 prime finishes: compare its "seconds" in
# results/runs/bond200.jsonl and its final "disk I/O GiB" and "heap peak MiB"
# in results/logs/bond200.log with the block-8 primes (v17 logs show raw key
# bytes, so expect about 7% less I/O from v18 alone). Keep 16 if it is
# faster, or no slower with clearly less I/O; otherwise go back to 8.
#
# Pause: create $SPILL/PAUSE; the run stops at the next phase boundary.
# Resume, after a pause, kill or reboot: run this script again. Finished
# primes are skipped and the current prime continues from its checkpoint.
cd "$(dirname "$0")/.."
SPILL=${SPILL:-spill/bond200}  # inside the repo (gitignored)
log() { echo "[$(date '+%F %T')] $*" >> results/logs/queue.log; }
log "start bond200 (v18, u32, all moments, 8 primes, 12 threads, block 16, spill $SPILL)"
results/dpenum_v18_u32.exe -n 200 --bond --threads 12 --shards 768 --block 16 --primes 8 \
    --spill "$SPILL" -v -o results/runs/bond200.jsonl >> results/logs/bond200.log 2>&1
code=$?
if [ $code -eq 3 ]; then log "bond200 paused"; else log "bond200 done (exit $code)"; fi
