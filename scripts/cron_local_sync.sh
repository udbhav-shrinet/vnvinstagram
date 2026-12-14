#!/bin/bash
set -euo pipefail

REPO_DIR="/home/udbhav/vnvinstagram"
cd "$REPO_DIR"

echo "=== Telemetry Sync Started: $(date) ===" >> "$REPO_DIR/cron_sync.log"

# Run full telemetry synchronization
python3 "$REPO_DIR/scripts/sync_all_telemetry.py" >> "$REPO_DIR/cron_sync.log" 2>&1 || true

# Commit and push if diff exists
git add data/ public/data/
if ! git diff --staged --quiet; then
    git commit -m "[skip ci] Local cron telemetry sync: $(date -u +'%Y-%m-%d %H:%M:%SZ')" >> "$REPO_DIR/cron_sync.log" 2>&1
    git push origin main >> "$REPO_DIR/cron_sync.log" 2>&1
    echo "[✓] Telemetry changes committed and pushed to main." >> "$REPO_DIR/cron_sync.log"
else
    echo "[-] No telemetry diffs detected." >> "$REPO_DIR/cron_sync.log"
fi

echo "=== Telemetry Sync Finished: $(date) ===" >> "$REPO_DIR/cron_sync.log"
