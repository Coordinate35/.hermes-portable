import json, re, sys, html
import requests

MOBILE_UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"

def cookie():
    import os, glob
    p = os.path.expanduser('~/.hermes/scripts/weibo_cookie.txt')
    if os.path.exists(p):
        return open(p).read().strip()
    return ''

h = {
    'User-Agent': MOBILE_UA,
    'Referer': 'https://m.weibo.cn/',
    'X-Requested-With': 'XMLHttpRequest',
    'Cookie': cookie(),
}

mid = sys.argv[1]
r = requests.get('https://m.weibo.cn/statuses/show?id=' + mid, headers=h, timeout=25)
print('HTTP', r.status_code, 'len', len(r.text))
try:
    j = r.json()
except Exception as e:
    print('JSON FAIL', e, r.text[:300]); sys.exit(1)
d = j.get('data', {})
print('ok=', j.get('ok'))
for k in ('id','created_at','source','repost_type','text','raw_text','pic_num','comments_count','reposts_count','attitudes_count'):
    v = d.get(k)
    if isinstance(v, str) and len(v) > 1500: v = v[:1500] + '...'
    print(k, '=', repr(v))
pi = d.get('page_info')
print('page_info =', json.dumps(pi, ensure_ascii=False) if pi else None)
print('hrefs =', re.findall(r'href="([^"]+)"', d.get('text','')))
json.dump(d, open('/tmp/rt_5370492525742985.json','w'), ensure_ascii=False, indent=1)
print('SAVED /tmp/rt_5370492525742985.json')
