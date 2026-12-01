import json, re, sys, requests

MOBILE_UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1"

def load_cookie():
    p = "/home/coordinate35/hermes_data/weibo_data/weibo_cookie.txt"
    try:
        with open(p) as f:
            return f.read().strip()
    except Exception:
        return None

def get_show(mid):
    cookie = load_cookie()
    headers = {
        "User-Agent": MOBILE_UA,
        "X-Requested-With": "XMLHttpRequest",
        "Referer": f"https://m.weibo.cn/detail/{mid}",
    }
    if cookie:
        headers["Cookie"] = cookie
    r = requests.get("https://m.weibo.cn/statuses/show", params={"id": mid}, headers=headers, timeout=25)
    return r.status_code, r.text[:200], (r.json() if r.status_code == 200 else None)

mid = "5370966626798068"
code, head, js = get_show(mid)
print("HTTP", code, head[:120])
if js:
    d = js.get("data", {})
    print("TEXT_HTML:", json.dumps(d.get("text"), ensure_ascii=False))
    print("RAW_TEXT:", json.dumps(d.get("raw_text"), ensure_ascii=False))
    print("PICS:", json.dumps(d.get("pics"), ensure_ascii=False)[:2000])
    print("PIC_NUM:", d.get("pic_num"))
    print("PAGE_INFO:", json.dumps(d.get("page_info"), ensure_ascii=False)[:2000])
    print("SOURCE:", d.get("source"))
    print("USER:", (d.get("user") or {}).get("screen_name"))
