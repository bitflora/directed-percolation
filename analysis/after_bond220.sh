#!/bin/bash
# Wait for the running bond220 job to exit, then start the site run
# (analysis/site190_queue.sh), so the two never share the machine. The site
# run starts only if bond220 actually finished (all 9 primes in
# results/runs/bond220.jsonl); after a pause or crash this logs that and exits
# without starting anything.
#
# Polls every 5 minutes for dpenum_v18_u32.exe, which the site run also uses:
# start this only while bond220 is the job running. Not reboot-proof: after a
# reboot, rerun bond220_queue.sh and then this script.
cd "$(dirname "$0")/.."
log() { echo "[$(date '+%F %T')] $*" >> results/logs/queue.log; }
log "after_bond220: waiting for bond220 to exit, then site${ORDER:-190}"
while tasklist //FI "IMAGENAME eq dpenum_v18_u32.exe" 2>/dev/null | grep -q dpenum_v18_u32; do
    sleep 300
done
lines=$(grep -c . results/runs/bond220.jsonl 2>/dev/null || echo 0)
if [ "$lines" -ge 9 ]; then
    log "after_bond220: bond220 has $lines primes; starting site${ORDER:-190}"
    exec bash analysis/site190_queue.sh
else
    log "after_bond220: bond220 exited with $lines of 9 primes; site run not started"
fi
