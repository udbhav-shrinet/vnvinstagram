#!/usr/bin/env python3
"""
Enrich competitor posts with authentic captions & titles extracted from embed metadata.
Also adds migration/status badges to South Pole and Varaha profiles.
"""

import json
import re
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

BASE_DIR = Path('/home/udbhav/vnvinstagram')
DATA_FILE = BASE_DIR / 'data' / 'instagram.json'
PUB_FILE = BASE_DIR / 'public' / 'data' / 'instagram.json'

def fetch_caption(shortcode):
    url = f"https://www.instagram.com/p/{shortcode}/embed/captioned/"
    try:
        r = requests.get(url, headers={'User-Agent': 'curl/8.23.0'}, timeout=5)
        if r.status_code != 200:
            return shortcode, None
        m = re.search(r'\"contextJSON\":\"(.*?)\"\}\]\]', r.text)
        if m:
            clean = json.loads(m.group(1).encode().decode('unicode_escape'))
            sm = clean.get('gql_data', {}).get('shortcode_media', {})
            edges = sm.get('edge_media_to_caption', {}).get('edges', [])
            if edges:
                cap = edges[0]['node']['text']
                return shortcode, cap
        # Fallback to meta description / body text regex
        cm = re.search(r'<div class=\"Caption\"[^>]*>(.*?)</div>', r.text, re.DOTALL)
        if cm:
            clean_html = re.sub(r'<[^>]+>', '', cm.group(1)).strip()
            if clean_html:
                return shortcode, clean_html
    except Exception:
        pass
    return shortcode, None

def main():
    with open(DATA_FILE) as f:
        db = json.load(f)

    # 1. Update Profile Badges
    if 'southpoleglobal' in db['accounts']:
        db['accounts']['southpoleglobal']['profile']['statusBadge'] = 'Inactive / Migrated to LinkedIn (May 2024)'
        db['accounts']['southpoleglobal']['profile']['statusNote'] = 'Channel is no longer regularly used. Official announcements shifted to LinkedIn.'
    if 'varaha.earth' in db['accounts']:
        db['accounts']['varaha.earth']['profile']['statusBadge'] = 'Inactive / Migrated to LinkedIn (May 2024)'
        db['accounts']['varaha.earth']['profile']['statusNote'] = 'Instagram activity paused; primary corporate and project offtake telemetry active on LinkedIn.'

    # 2. Collect shortcodes that need captions
    shortcodes_to_fetch = []
    for h, acc in db['accounts'].items():
        if h == 'valuenetworkventures':
            continue
        for p in acc.get('posts', []):
            if 'Update from @' in p.get('title', '') or not p.get('fullCaption'):
                shortcodes_to_fetch.append(p['shortcode'])

    print(f"[*] Fetching authentic captions for {len(shortcodes_to_fetch)} competitor posts...")
    caption_map = {}
    with ThreadPoolExecutor(max_workers=25) as executor:
        futures = {executor.submit(fetch_caption, sc): sc for sc in shortcodes_to_fetch}
        for fut in as_completed(futures):
            sc, cap = fut.result()
            if cap:
                caption_map[sc] = cap

    print(f"[+] Successfully extracted {len(caption_map)}/{len(shortcodes_to_fetch)} authentic captions!")

    # 3. Update posts with new captions and titles
    for h, acc in db['accounts'].items():
        for p in acc.get('posts', []):
            sc = p['shortcode']
            if sc in caption_map:
                full_c = caption_map[sc].strip()
                p['fullCaption'] = full_c
                p['caption'] = full_c
                # Extract first meaningful line as title
                first_line = full_c.split('\n')[0].strip()
                first_line = re.sub(r'^[^\w#]+', '', first_line) # strip leading emojis/punct if any
                p['title'] = first_line[:90].strip() or f"Post by @{h}"
            elif 'Update from @' in p.get('title', ''):
                # Format fallback with post metadata
                p['title'] = f"{acc['profile']['name']} {p.get('type', 'Post')} (/{sc})"

    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(db, f, indent=2)
    with open(PUB_FILE, 'w', encoding='utf-8') as f:
        json.dump(db, f, indent=2)

    print("[✓] Updated instagram.json and public/data/instagram.json with enriched titles and status badges!")

if __name__ == '__main__':
    main()
