import os
import requests
import random
import time
from datetime import datetime, timezone
from fpdf import FPDF

WORKER_REDIRECT_URL = "https://workers.dev"
GITHUB_PAGES_BASE = "https://github.io"

# Your 5 Cloudflare Video Downloader Sites
SITES = [
    {
        "name": "TinkSnap",
        "url": "https://tinksnap.pages.dev/",
        "platform": "TikTok",
        "keywords": [
            "Download TikTok Video Without Watermark HD 2026",
            "Save TikTok Videos MP4 Free Online No App",
            "TikTok Watermark Remover Fast Online Tool",
            "Download TikTok Slideshow and Audio MP3 Free",
            "TikTok Video Downloader for iPhone and Android 2026"
        ]
    },
    {
        "name": "InstaGrab",
        "url": "https://instagrabreels.pages.dev/",
        "platform": "Instagram",
        "keywords": [
            "Download Instagram Reels Video 1080p Free Online",
            "Save Instagram Videos and Photos HD No Login",
            "Instagram Story and Reels Downloader Fast 2026",
            "Convert Instagram Reels to MP4 Direct Download",
            "Best Free Instagram Video Saver Online Tool"
        ]
    },
    {
        "name": "XVideoSave",
        "url": "https://xvideos-save.pages.dev/",
        "platform": "X (Twitter)",
        "keywords": [
            "Download X Twitter Videos and GIFs HD MP4 Free",
            "Save Twitter Videos Online Fast No Software",
            "X Video Downloader 1080p Direct Link 2026",
            "Convert Twitter GIFs to MP4 Free Online Tool",
            "Best X Twitter Media Downloader for Mobile and PC"
        ]
    },
    {
        "name": "FBSave HD",
        "url": "https://fb-save-hd.pages.dev/",
        "platform": "Facebook",
        "keywords": [
            "Download Facebook Videos and Reels in 1080p MP4 Free",
            "Save Facebook Live Videos HD Online Fast",
            "Facebook Reels Downloader Without App 2026",
            "Convert Facebook Video to MP4 Full HD Free",
            "Best Online Facebook Video Saver Tool Free"
        ]
    },
    {
        "name": "PinSave HD",
        "url": "https://pinsavehd.pages.dev/",
        "platform": "Pinterest",
        "keywords": [
            "Download Pinterest Videos Idea Pins and Images Free",
            "Save Pinterest Videos in 1080p MP4 Online",
            "Pinterest Video and GIF Downloader Fast 2026",
            "Download High Resolution Pinterest Images Free Tool",
            "Best Pinterest Media Saver Online No Watermark"
        ]
    }
]

def create_seo_page(site, kw, index):
    os.makedirs("posts", exist_ok=True)
    slug = f"{site['name'].lower().replace(' ', '')}-{int(time.time())}-{index}.html"
    filepath = f"posts/{slug}"
    
    # Cross-linking bar to boost SEO for all 5 sites
    other_links = " | ".join([f'<a href="{s["url"]}" target="_blank">{s["name"]} ({s["platform"]})</a>' for s in SITES])
    
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{kw} - {site['name']}</title>
    <meta name="description" content="Use {site['name']} to {kw}. Free, fast, unlimited online video downloader in HD MP4 without registration.">
    <style>
        body {{ font-family: Arial, sans-serif; background: #f0f2f5; color: #1c1e21; text-align: center; padding: 30px 15px; }}
        .container {{ max-width: 700px; margin: auto; background: #fff; padding: 35px; border-radius: 14px; box-shadow: 0 4px 20px rgba(0,0,0,0.08); }}
        h1 {{ font-size: 26px; color: #0f172a; margin-bottom: 15px; }}
        p {{ font-size: 16px; color: #475569; line-height: 1.6; }}
        .btn-primary {{ display: inline-block; margin: 15px 10px; padding: 16px 30px; background: #2563eb; color: #fff; text-decoration: none; font-size: 18px; font-weight: bold; border-radius: 8px; }}
        .btn-secondary {{ display: inline-block; margin: 15px 10px; padding: 16px 30px; background: #16a34a; color: #fff; text-decoration: none; font-size: 18px; font-weight: bold; border-radius: 8px; }}
        .tools-bar {{ margin-top: 35px; padding-top: 20px; border-top: 1px solid #e2e8f0; font-size: 14px; }}
        .tools-bar a {{ color: #2563eb; text-decoration: none; margin: 0 5px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{kw}</h1>
        <p>Looking for a fast, free, and reliable way to save {site['platform']} media? Use <strong>{site['name']}</strong> to download videos, reels, and images in Full HD MP4 without watermarks or software installation.</p>
        <div>
            <a class="btn-primary" href="{site['url']}" target="_blank">🚀 OPEN {site['name'].upper()} DOWNLOADER</a>
            <a class="btn-secondary" href="{WORKER_REDIRECT_URL}" target="_blank">⚡ DIRECT FAST SERVER</a>
        </div>
        <div class="tools-bar">
            <strong>Our Free Social Media Downloaders:</strong><br><br>
            {other_links}
        </div>
    </div>
</body>
</html>"""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    return f"{GITHUB_PAGES_BASE}/{filepath}"

def generate_pdf(site, kw, index):
    os.makedirs("pdfs", exist_ok=True)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    safe_kw = kw.encode("latin-1", "ignore").decode("latin-1")
    pdf.multi_cell(0, 10, f"{site['name']} Official Guide:\n{safe_kw}", align="C")
    pdf.ln(10)
    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 8, f"Download {site['platform']} videos in Full HD MP4 instantly using our free web tool. No registration or app required.")
    pdf.ln(15)
    pdf.set_font("Arial", "B", 14)
    pdf.set_text_color(0, 0, 255)
    pdf.cell(0, 10, f">>> OPEN {site['name'].upper()} FREE TOOL <<<", ln=True, align="C", link=site["url"])
    pdf.ln(8)
    pdf.cell(0, 10, ">>> FAST DIRECT DOWNLOAD SERVER <<<", ln=True, align="C", link=WORKER_REDIRECT_URL)
    pdf.output(f"pdfs/{site['name'].lower()}_{int(time.time())}_{index}.pdf")

def update_feeds_and_sitemap(items):
    # 1. Update RSS feed.xml
    rss_items = ""
    pub_date = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    for title, link in items:
        safe_title = title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        rss_items += f"""
        <item>
            <title>{safe_title}</title>
            <link>{link}</link>
            <description>Free online tool to {safe_title} in HD quality.</description>
            <pubDate>{pub_date}</pubDate>
        </item>"""

    rss_content = f"""<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">
<channel>
    <title>Free Social Media Video Downloaders Hub</title>
    <link>{GITHUB_PAGES_BASE}</link>
    <description>Download TikTok, Instagram, X, Facebook, and Pinterest videos in HD MP4.</description>
    {rss_items}
</channel>
</rss>"""
    with open("feed.xml", "w", encoding="utf-8") as f:
        f.write(rss_content)

    # 2. Update sitemap.xml for Google & Bing
    all_urls = [s["url"] for s in SITES] + [link for _, link in items]
    url_tags = "\n".join([f"  <url><loc>{u}</loc><changefreq>hourly</changefreq></url>" for u in all_urls])
    sitemap_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://sitemaps.org">
{url_tags}
</urlset>"""
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap_content)

def ping_indexnow(urls):
    # Instant indexing ping to Bing / Yahoo / DuckDuckGo
    try:
        key = "a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6"
        with open(f"{key}.txt", "w") as f:
            f.write(key)
        payload = {
            "host": "mohamedbnnny-tech.github.io",
            "key": key,
            "keyLocation": f"{GITHUB_PAGES_BASE}/{key}.txt",
            "urlList": urls
        }
        requests.post("https://indexnow.org", json=payload, timeout=10)
    except Exception:
        pass

if __name__ == "__main__":
    published_items = []
    # Generate 3 pages per site = 15 targeted SEO pages every hour (360 pages/day)
    for idx, site in enumerate(SITES):
        chosen_kws = random.sample(site["keywords"], 3)
        for k_idx, kw in enumerate(chosen_kws):
            # Add dynamic year/modifier to make every URL unique
            modifier = random.choice(["Free Online", "No Watermark", "Fast HD", "Direct MP4", "2026 Edition"])
            full_kw = f"{kw} - {modifier}"
            page_url = create_seo_page(site, full_kw, f"{idx}_{k_idx}")
            published_items.append((full_kw, page_url))
            with open("published_links.txt", "a", encoding="utf-8") as f:
                f.write(page_url + "\n")
        # Generate 1 PDF per site every run
        generate_pdf(site, site["keywords"][0], idx)

    update_feeds_and_sitemap(published_items)
    ping_indexnow([link for _, link in published_items])
    print(f"Generated {len(published_items)} SEO pages, PDFs, Sitemap, and RSS feed for all 5 sites!")
