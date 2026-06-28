import urllib.request
import urllib.parse
import re

print("=== 搜索 Flush Door 专利相关信息 ===\n")

keywords = [
    "flush door patent classification IPC",
    "flush door 纯平门 齐平门 零面差门 专利",
    "flush panel door E06B patent technology",
    "incopat patent search flush door",
]

for kw in keywords:
    print(f"--- 关键词: {kw} ---")
    try:
        url = "https://www.google.com/search?q=" + urllib.parse.quote(kw) + "&hl=zh-CN"
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            }
        )
        resp = urllib.request.urlopen(req, timeout=10)
        html = resp.read().decode("utf-8", errors="ignore")

        # Find all visible result snippets
        results = re.findall(r'<div[^>]*class="[^"]*BNeawe[^"]*"[^>]*>(.*?)</div>', html, re.DOTALL)
        for r in results[:6]:
            clean = re.sub(r'<[^>]+>', "", r).strip()
            if clean and len(clean) > 30:
                print(clean[:200])
                print()
    except Exception as e:
        print(f"  Error: {e}")
    print()

print("=== 搜索完成 ===")
