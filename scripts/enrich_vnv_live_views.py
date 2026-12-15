#!/usr/bin/env python3
"""
Fetch authentic live metrics for ALL 373 posts of @valuenetworkventures:
- Reels: extract real video_view_count directly from live Instagram embed API.
- Photos/Images: strictly set views = 0.
- Extract real likes and comments.
- Extract real active thumbnail image URLs from EmbeddedMediaImage.
"""

import json
import re
import time
import urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_DIR = Path('/home/udbhav/vnvinstagram')
DATA_FILE = BASE_DIR / 'data' / 'instagram.json'
PUBLIC_DATA_FILE = BASE_DIR / 'public' / 'data' / 'instagram.json'
FOLLOWERS = 784

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
}

def fetch_post_live(sc):
    url = f"https://www.instagram.com/p/{sc}/embed/captioned/"
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
            
            v_m = re.search(r'video_view_count[^\d:]*:\s*(\d+)', html) or re.search(r'video_play_count[^\d:]*:\s*(\d+)', html)
            l_m = re.search(r'edge_liked_by[^{]*\{[^:]*:\s*(\d+)', html)
            if not l_m:
                l_m = re.search(r'data-log-event=\"likeCountClick\"[^>]*>([0-9,]+)\s*likes?', html)
            c_m = re.search(r'edge_media_to_comment[^{]*\{[^:]*:\s*(\d+)', html)
            if not c_m:
                c_m = re.search(r'data-log-event=\"captionCommentsClick\"[^>]*>View all\s*([0-9,]+)\s*comments?', html)
                
            is_image = ('data-media-type="GraphImage"' in html or 'data-media-type=\\"GraphImage\\"' in html)
            is_video = bool(v_m) or ('video' in html.lower() and not is_image)
            
            views = int(v_m.group(1)) if (v_m and is_video and not is_image) else 0
            likes = int(l_m.group(1).replace(',', '')) if l_m else 0
            comments = int(c_m.group(1).replace(',', '')) if c_m else 0
            
            thumb_m = re.search(r'<img[^>]+class=\"[^\"]*EmbeddedMediaImage[^\"]*\"[^>]+src=\"([^\"]+)\"', html)
            thumb_url = thumb_m.group(1).replace('&amp;', '&') if thumb_m else None
            
            return sc, is_video and not is_image, views, likes, comments, thumb_url, None
    except Exception as e:
        return sc, False, 0, 0, 0, None, str(e)

def main():
    print("[*] Loading VNV Instagram dataset...")
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        store = json.load(f)
        
    vnv_account = store.get('accounts', {}).get('valuenetworkventures')
    if not vnv_account:
        print("[-] valuenetworkventures not found in accounts!")
        return
        
    posts = vnv_account.get('posts', [])
    print(f"[*] Total VNV posts to process: {len(posts)}")
    
    sc_map = {p['shortcode']: p for p in posts if p.get('shortcode')}
    
    t0 = time.time()
    reels_updated = 0
    images_updated = 0
    
    with ThreadPoolExecutor(max_workers=20) as ex:
        futures = {ex.submit(fetch_post_live, sc): sc for sc in sc_map.keys()}
        for i, fut in enumerate(as_completed(futures), 1):
            sc, is_vid, views, likes, comments, thumb, err = fut.result()
            p = sc_map.get(sc)
            if not p:
                continue
                
            p['isReel'] = bool(is_vid)
            p['type'] = 'Reel' if is_vid else 'Photo'
            p['mediaType'] = 'reel' if is_vid else 'image'
            
            # User rule: for photos/images, views are strictly 0. For reels, views are live actual data!
            p['views'] = views if is_vid else 0
            if likes > 0: p['likes'] = likes
            if comments > 0: p['comments'] = comments
            if thumb: p['thumbnail'] = thumb
            
            p['engagementRate'] = round((((p.get('likes', 0) + p.get('comments', 0)) / FOLLOWERS) * 100), 2)
            
            if is_vid: reels_updated += 1
            else: images_updated += 1
            
            if i % 50 == 0 or i == len(sc_map):
                print(f"[{i}/{len(sc_map)}] Processed... (Reels: {reels_updated}, Photos: {images_updated})")
                
    elapsed = time.time() - t0
    print(f"\n[✓] Completed live metric enrichment in {elapsed:.2f}s!")
    print(f"    Total posts: {len(posts)}")
    print(f"    Reels (with real live views): {reels_updated}")
    print(f"    Photos (views strictly = 0): {images_updated}")
    
    # Store ONLY valuenetworkventures
    store['accounts'] = {'valuenetworkventures': vnv_account}
    store['meta']['target'] = 'valuenetworkventures'
    store['meta']['totalPostsTracked'] = len(posts)
    store['meta']['lastUpdated'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    
    for dest in [DATA_FILE, PUBLIC_DATA_FILE]:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with open(dest, 'w', encoding='utf-8') as fp:
            json.dump(store, fp, indent=2, ensure_ascii=False)
        print(f"[✓] Saved {dest}")

if __name__ == '__main__':
    main()
