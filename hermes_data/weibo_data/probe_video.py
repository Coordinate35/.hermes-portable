import requests, re
MOBILE_UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
H = {'User-Agent': MOBILE_UA, 'Referer': 'https://m.weibo.cn/'}

for u in ['https://video.weibo.com/show?fid=1034:5370204092563488', 'http://t.cn/AXTDKgbQ']:
    try:
        r = requests.get(u, headers=H, timeout=25, allow_redirects=True)
        m = re.search(r'<title>(.*?)</title>', r.text, re.S)
        print(u, '->', r.status_code, len(r.text), 'final:', r.url, 'title:', (m.group(1).strip() if m else None))
    except Exception as e:
        print(u, 'ERR', e)
