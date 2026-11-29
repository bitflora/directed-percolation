#!/bin/bash
# Site series to order 190, all four moments, 31-bit residues (u32 build),
# out of core, dpenum v18, 12 threads. Jensen's site length is 158; this is
# about the same extension (+32 terms) that bond200 made over 171.
#
# Primes: in site158.json the largest coefficient (mu02) has 177 bits and
# grows about 1.15 bits per term (131/154/177 bits at 118/138/158), so about
# 214 bits at 190. Seven 31-bit primes (217 bits, signed) would leave almost
# no margin, so eight carry it and a ninth verifies.
#
# Size: site peak states were 2.20 M / 5.17 M / 13.5 M at 136 / 146 / 158,
# about x1.084 per term, so about 180 M at 190, close to bond200's 161 M
# (26 GB peak layer, 70-90 min per prime on this machine at 12 threads). So
# expect roughly 1.5 h per prime and 13-15 h for all nine. ORDER=200 would be
# about 400 M states, roughly 3.5 h per prime.
#
# Shards and block: bond200's layer size ran at 768 shards with a heap peak
# near 1.6 GB at block 16 (trial185); 1024 shards leave room for a larger layer
# than projected. Watch "heap peak MiB" in results/logs/site$ORDER.log.
#
# Pause: create $SPILL/PAUSE; the run stops at the next phase boundary.
# Resume, after a pause, kill or reboot: run this script again (remove PAUSE
# first). Finished primes are skipped and the current prime continues from
# its checkpoint.
cd "$(dirname "$0")/.."
ORDER=${ORDER:-190}
SPILL=${SPILL:-spill/site$ORDER}  # inside the repo (gitignored)
BLOCK=${BLOCK:-16}
SHARDS=${SHARDS:-1024}
log() { echo "[$(date '+%F %T')] $*" >> results/logs/queue.log; }
log "start site$ORDER (v18, u32, all moments, 9 primes, 12 threads, block $BLOCK, $SHARDS shards, spill $SPILL)"
results/dpenum_v18_u32.exe -n $ORDER --site --threads 12 --shards $SHARDS --block $BLOCK --primes 9 \
    --spill "$SPILL" -v -o results/runs/site$ORDER.jsonl >> results/logs/site$ORDER.log 2>&1
code=$?
if [ $code -eq 3 ]; then log "site$ORDER paused"; else log "site$ORDER done (exit $code)"; fi
