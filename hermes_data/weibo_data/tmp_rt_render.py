import sys, os, json, re, requests
sys.path.insert(0, os.path.expanduser("~/.hermes/scripts"))
import weibo_monitor as w

MOBILE_UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1"

hdrs = dict(w.HEADERS)
hdrs.update({"Referer": "https://m.weibo.cn/"})

mid = "5370966626798068"
r = requests.get(f"https://m.weibo.cn/status/{mid}?_=2", headers=hdrs, cookies=w.COOKIES, timeout=25)
print("HTTP", r.status_code, "len", len(r.text), "visitor_wall" if "Sina Visitor System" in r.text else "ok")

m = re.search(r'"text":\s*("(?:[^"\\]|\\.)*")', r.text)
if m:
    try:
        decoded = json.loads(m.group(1))
    except Exception:
        decoded = m.group(1)
    print("RENDER_TEXT_HTML:", decoded[:800])

for kw in ["展开全文", "查看全文", "查看更多"]:
    print(kw, r.text.count(kw))

for url in ["http://t.cn/AXHhCrvJ", "https://video.weibo.com/show?fid=1034:5370965505540227"]:
    try:
        rr = requests.get(url, headers={"User-Agent": MOBILE_UA}, timeout=25, allow_redirects=True)
        print("URL", url, "->", rr.status_code, rr.url[:140], "len", len(rr.content))
        t = re.search(r"<title>(.*?)</title>", rr.text, re.S)
        if t:
            print("  TITLE:", t.group(1).strip()[:140])
    except Exception as e:
        print("URL", url, "ERR", e)
