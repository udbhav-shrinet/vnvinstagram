#!/usr/bin/env python3
"""
Fetch 1-Year YouTube Video Data for Tracked Competitors:
1. Alt Carbon (UCxLqMv8X7dTIe1lNH8ryeIw)
2. Mati Carbon (UCSMNbOshi1ZyP7Nt0pManaQ)
3. South Pole (UCi4ndp_DVmBW1lJYiBYQAHg)
"""

import json
import os
import sys
import json
import requests
from datetime import datetime, timezone, timedelta
from pathlib import Path

# Safe API key resolution with graceful error handling
API_KEY = os.environ.get("YOUTUBE_API_KEY") or "AIzaSyDBlkjg_d1reAKjLeA0Z2eZswhpHGso1II"

BASE_DIR = Path('/home/udbhav/vnvinstagram')
OUT_FILE = BASE_DIR / 'data' / 'youtube.json'
PUBLIC_OUT_FILE = BASE_DIR / 'public' / 'data' / 'youtube.json'

CHANNELS = [
    {
        "id": "UCxobJjK9pCWmXJKNbzbaAWA",
        "name": "Value Network Ventures",
        "handle": "valuenetworkventures",
        "color": "#059669"
    },
    {
        "id": "UCxLqMv8X7dTIe1lNH8ryeIw",
        "name": "Alt Carbon",
        "handle": "altcarbon",
        "color": "#3b82f6"
    },
    {
        "id": "UCSMNbOshi1ZyP7Nt0pManaQ",
        "name": "Mati Carbon",
        "handle": "maticarbon",
        "color": "#ec4899"
    },
    {
        "id": "UCSTeTQW7DuBJqQlqqMNREsg",
        "name": "Boomitra",
        "handle": "boomitra",
        "color": "#f59e0b"
    },
    {
        "id": "UCi4ndp_DVmBW1lJYiBYQAHg",
        "name": "South Pole",
        "handle": "southpole",
        "color": "#06b6d4"
    }
]

# One year cutoff
ONE_YEAR_AGO = datetime.now(timezone.utc) - timedelta(days=365)
IST_TZ = timezone(timedelta(hours=5, minutes=30))

def parse_duration(d_str):
    # e.g. PT1M26S, PT58M15S
    import re
    m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', d_str or '')
    if not m: return 0
    h = int(m.group(1) or 0)
    mins = int(m.group(2) or 0)
    s = int(m.group(3) or 0)
    return h * 3600 + mins * 60 + s

def main():
    if not API_KEY:
        print("[!] Warning: YOUTUBE_API_KEY environment variable is not set. Skipping YouTube ingestion safely.", file=sys.stderr)
        return

    print(f"[*] Starting YouTube 1-Year Ingestion for {len(CHANNELS)} competitors...")
    yt_store = {"channels": {}, "videos": [], "meta": {"lastUpdated": datetime.now(timezone.utc).isoformat()}}

    # 1. Fetch Channel Stats & Uploads Playlist
    ch_ids = [c["id"] for c in CHANNELS]
    url = f"https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics,contentDetails&id={','.join(ch_ids)}&key={API_KEY}"
    try:
        r = requests.get(url, timeout=10)
        res = r.json()
        if "error" in res:
            print(f"[!] YouTube API Error: {res['error'].get('message', res['error'])}", file=sys.stderr)
            return
    except Exception as e:
        print(f"[!] Network error connecting to YouTube Data API: {e}", file=sys.stderr)
        return

    uploads_map = {}
    for item in res.get("items", []):
        cid = item["id"]
        c_info = next((c for c in CHANNELS if c["id"] == cid), None)
        if not c_info: continue
        
        snippet = item["snippet"]
        stats = item["statistics"]
        uploads_id = item["contentDetails"]["relatedPlaylists"]["uploads"]
        uploads_map[cid] = uploads_id

        yt_store["channels"][c_info["handle"]] = {
            "channelId": cid,
            "title": snippet["title"],
            "handle": c_info["handle"],
            "color": c_info["color"],
            "subscribers": int(stats.get("subscriberCount") or 0),
            "totalVideos": int(stats.get("videoCount") or 0),
            "totalViews": int(stats.get("viewCount") or 0),
            "thumbnail": snippet["thumbnails"]["default"]["url"],
            "customUrl": snippet.get("customUrl", "")
        }
        print(f"  [+] Channel {snippet['title']}: {stats.get('subscriberCount')} subs, {stats.get('videoCount')} videos")

    # 2. Fetch Videos in 1-Year Window from Uploads Playlist
    all_videos = []
    for cid, up_id in uploads_map.items():
        c_info = next((c for c in CHANNELS if c["id"] == cid), None)
        handle = c_info["handle"]
        
        page_token = ""
        while True:
            p_url = f"https://www.googleapis.com/youtube/v3/playlistItems?part=snippet&playlistId={up_id}&maxResults=50&pageToken={page_token}&key={API_KEY}"
            p_res = requests.get(p_url).json()
            items = p_res.get("items", [])
            if not items: break

            vid_ids = []
            item_map = {}
            for it in items:
                v_snippet = it["snippet"]
                vid_id = v_snippet["resourceId"]["videoId"]
                pub_at = v_snippet["publishedAt"]
                pub_dt = datetime.fromisoformat(pub_at.replace("Z", "+00:00"))
                
                # Filter to past 1 year
                if pub_dt >= ONE_YEAR_AGO:
                    vid_ids.append(vid_id)
                    item_map[vid_id] = (v_snippet, pub_dt)

            if vid_ids:
                # Fetch statistics & duration for batch
                v_url = f"https://www.googleapis.com/youtube/v3/videos?part=statistics,contentDetails&id={','.join(vid_ids)}&key={API_KEY}"
                v_res = requests.get(v_url).json()
                for v_item in v_res.get("items", []):
                    v_id = v_item["id"]
                    v_snippet, pub_dt = item_map[v_id]
                    v_stats = v_item.get("statistics", {})
                    v_details = v_item.get("contentDetails", {})
                    dur_sec = parse_duration(v_details.get("duration", ""))
                    
                    ist_dt = pub_dt.astimezone(IST_TZ)
                    views = int(v_stats.get("viewCount") or 0)
                    likes = int(v_stats.get("likeCount") or 0)
                    comments = int(v_stats.get("commentCount") or 0)

                    all_videos.append({
                        "id": v_id,
                        "channelId": cid,
                        "channelTitle": c_info["name"],
                        "handle": handle,
                        "color": c_info["color"],
                        "title": v_snippet["title"],
                        "description": v_snippet.get("description", "")[:280],
                        "publishedAt": pub_dt.isoformat(),
                        "timestamp": int(pub_dt.timestamp() * 1000),
                        "dateStr": ist_dt.strftime("%b %d, %Y"),
                        "timeStr": ist_dt.strftime("%I:%M %p"),
                        "views": views,
                        "likes": likes,
                        "comments": comments,
                        "durationSec": dur_sec,
                        "durationFormatted": f"{dur_sec//60}:{dur_sec%60:02d}",
                        "thumbnail": v_snippet.get("thumbnails", {}).get("medium", {}).get("url") or f"https://i.ytimg.com/vi/{v_id}/mqdefault.jpg",
                        "url": f"https://www.youtube.com/watch?v={v_id}"
                    })

            page_token = p_res.get("nextPageToken")
            # If oldest video in playlist items is older than 1 year, stop pagination
            last_pub = items[-1]["snippet"]["publishedAt"]
            last_dt = datetime.fromisoformat(last_pub.replace("Z", "+00:00"))
            if not page_token or last_dt < ONE_YEAR_AGO:
                break

    # Sort descending
    all_videos.sort(key=lambda x: x["timestamp"], reverse=True)
    yt_store["videos"] = all_videos
    yt_store["meta"]["totalVideos1Year"] = len(all_videos)

    print(f"[✓] Completed YouTube Ingestion! {len(all_videos)} videos within past 1 year.")
    for h, ch in yt_store["channels"].items():
        ch_vids = [v for v in all_videos if v["handle"] == h]
        print(f"    • {ch['title']}: {len(ch_vids)} videos (1Y views: {sum(v['views'] for v in ch_vids):,})")

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(yt_store, f, indent=2)
    with open(PUBLIC_OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(yt_store, f, indent=2)

if __name__ == '__main__':
    main()
