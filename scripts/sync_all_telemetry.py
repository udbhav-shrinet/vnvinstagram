#!/usr/bin/env python3
"""
Orchestrate multi-platform telemetry synchronization for VNV & competitors:
1. harvest_all_competitors_instagram.py (Instagram: VNV + 4 competitors)
2. build_linkedin_dataset.py (LinkedIn: 4-month lookback)
3. fetch_youtube_competitors.py (YouTube: 1-year lookback)
4. timesfm_trend_velocity.py (TimesFM AI Forecasting & Trends)

Synchronizes all output JSON files from data/ into public/data/.
Error-resilient: Platform failures are caught and logged without breaking downstream steps.
"""

import os
import sys
import shutil
import subprocess
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = BASE_DIR / "scripts"
DATA_DIR = BASE_DIR / "data"
PUBLIC_DATA_DIR = BASE_DIR / "public" / "data"

STEPS = [
    ("Instagram Telemetry (VNV + Competitors)", SCRIPTS_DIR / "harvest_all_competitors_instagram.py"),
    ("LinkedIn Telemetry Dataset", SCRIPTS_DIR / "build_linkedin_dataset.py"),
    ("YouTube Competitor Intel", SCRIPTS_DIR / "fetch_youtube_competitors.py"),
    ("TimesFM Trend Velocity Forecast", SCRIPTS_DIR / "timesfm_trend_velocity.py"),
]

def run_step(name, script_path):
    print(f"\n{'='*70}\n[▶] Running: {name}\n{'='*70}", flush=True)
    if not script_path.exists():
        print(f"[-] Script not found: {script_path}. Skipping.", flush=True)
        return False

    t0 = time.time()
    try:
        # Run script with current python interpreter
        result = subprocess.run(
            [sys.executable, str(script_path)],
            cwd=str(BASE_DIR),
            check=True,
            timeout=600
        )
        elapsed = time.time() - t0
        print(f"[✓] {name} completed successfully in {elapsed:.1f}s.", flush=True)
        return True
    except subprocess.TimeoutExpired:
        print(f"[!] Warning: {name} timed out after 600s. Continuing pipeline.", flush=True)
        return False
    except subprocess.CalledProcessError as e:
        print(f"[!] Warning: {name} exited with code {e.returncode}. Continuing pipeline.", flush=True)
        return False
    except Exception as e:
        print(f"[!] Unexpected error in {name}: {e}. Continuing pipeline.", flush=True)
        return False

def sync_data_directories():
    print(f"\n{'='*70}\n[▶] Synchronizing data/ -> public/data/\n{'='*70}", flush=True)
    PUBLIC_DATA_DIR.mkdir(parents=True, exist_ok=True)
    
    synced = 0
    if DATA_DIR.exists():
        for item in DATA_DIR.glob("*.json"):
            dest = PUBLIC_DATA_DIR / item.name
            shutil.copy2(item, dest)
            synced += 1
            print(f"  [✓] Synced: {item.name} -> public/data/{item.name}", flush=True)
            
    print(f"[✓] Total {synced} JSON data stores synchronized to public/data/.", flush=True)

def main():
    print("[*] Starting full multi-platform telemetry pipeline...", flush=True)
    start_time = time.time()
    
    results = {}
    for name, script in STEPS:
        success = run_step(name, script)
        results[name] = success

    sync_data_directories()

    total_time = time.time() - start_time
    print(f"\n{'='*70}\n[✓] Telemetry Pipeline Complete in {total_time:.1f}s\n{'='*70}", flush=True)
    for name, success in results.items():
        status = "PASSED" if success else "FAILED / WARNED"
        print(f"  - {name}: {status}", flush=True)

if __name__ == '__main__':
    main()
