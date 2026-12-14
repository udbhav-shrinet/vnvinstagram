#!/usr/bin/env python3
"""
Fast Resumed Bulk Harvester for @pluctv.
Resumes from post 742 using iterator_1EIWjOIT.json.xz.
Pushes batch size to 50 items per query to complete all 1886 posts.
Directly extracts fields from p._node to bypass per-post HTTP requests.
"""

import os
import sys
import time
import lzma
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
import instaloader
from instaloader.nodeiterator import NodeIterator

# Configure terminal output
sys.stdout.reconfigure(line_buffering=True)
sys.stderr.reconfigure(line_buffering=True)

BASE_DIR = Path('/home/udbhav/pluc-insta')
TARGET_DIR = BASE_DIR / 'pluctv'
DATA_FILE = BASE_DIR / 'data' / 'instagram.json'
PUBLIC_DATA_FILE = BASE_DIR / 'public' / 'data' / 'instagram.json'
RESUME_FILE = TARGET_DIR / 'iterator_1EIWjOIT.json.xz'

# 1. Maximize GraphQL page length (Instagram max is 50)
NodeIterator._graphql_page_length = 50

# 2. Setup Instaloader
L = instaloader.Instaloader(
    download_pictures=False,
    download_videos=False,
    download_video_thumbnails=False,
    download_geotags=False,
    download_comments=False,
    save_metadata=True,
    compress_json=True,
    dirname_pattern=str(TARGET_DIR)
)

# Bypass sleep loops
L.context.sleep = lambda *args, **kwargs: None
L.context.do_sleep = lambda *args, **kwargs: None

def log(msg):
    ts = datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] {msg}", flush=True)

def main():
    log("=================================================================")
    log(" Resuming Bulk Instagram Harvester for @pluctv")
    log(" Target: Posts 743 through 1886+")
    log("=================================================================")

    if not RESUME_FILE.exists():
        log(f"[-] Resume file {RESUME_FILE} not found!")
        sys.exit(1)

    profile = instaloader.Profile.from_username(L.context, 'pluctv')
    total_lifetime = profile.mediacount or 1886
    log(f"[+] Total lifetime posts on Instagram: {total_lifetime}")

    it = profile.get_posts()
    frozen = instaloader.load_structure_from_file(L.context, str(RESUME_FILE))
    it.thaw(frozen)
    start_index = it.total_index
    log(f"[✓] Successfully thawed iterator at post #{start_index}")

    count = 0
    t0 = time.time()
    
    for post in it:
        node = post._node
        shortcode = node.get('shortcode') or node.get('code')
        count += 1
        current_num = start_index + count
        
        # Save individual json.xz to disk so archive is durable
        date_utc = post.date_utc.strftime('%Y-%m-%d_%H-%M-%S_UTC')
        json_path = TARGET_DIR / f"{date_utc}.json.xz"
        if not json_path.exists() or json_path.stat().st_size == 0:
            with lzma.open(json_path, 'wt') as fp:
                json.dump({"node": node, "instaloader": {"version": instaloader.__version__}}, fp)

        if count % 25 == 0 or current_num >= total_lifetime:
            elapsed = time.time() - t0
            rate = count / max(1, elapsed)
            log(f"[{current_num}/{total_lifetime}] Saved #{current_num}: {shortcode} ({post.date_utc.strftime('%Y-%m-%d')}) | {rate:.1f} posts/sec")
            
            # Save updated resume iterator
            new_frozen = it.freeze()
            instaloader.save_structure_to_file(new_frozen, str(RESUME_FILE))

        if current_num >= total_lifetime + 50:
            log("[✓] Reached end of profile timeline!")
            break

    log(f"[✓] Harvest complete! Downloaded {count} additional posts (Total indexed: {start_index + count}).")
    log("[*] Triggering dataset compilation and live sync...")
    os.system("python3 /home/udbhav/pluc-insta/scripts/ingest_downloaded_json_xz.py")

if __name__ == '__main__':
    main()
