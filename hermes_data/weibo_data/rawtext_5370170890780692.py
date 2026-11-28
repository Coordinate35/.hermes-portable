import json
import urllib.request

MOBILE_UA = (
    'Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) '
    'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1'
)
COOKIE = None
# reuse cookie from monitor script if available
import re, os
mp = os.path.expanduser('~/.hermes/scripts/weibo_monitor.py')
src = open(mp, encoding='utf-8').read()
m = re.search(r'WEIBO_COOKIE\s*=\s*[\'"](.+?)[\'"]\s*$', src, re.M)
if m:
    COOKIE = m.group(1)
print('cookie found:', bool(COOKIE), 'len:', len(COOKIE or ''))


def show(wid):
    url = 'https://m.weibo.cn/statuses/show?id=' + wid
    h = {
        'User-Agent': MOBILE_UA,
        'X-Requested-With': 'XMLHttpRequest',
        'Referer': 'https://m.weibo.cn/detail/' + wid,
    }
    if COOKIE:
        h['Cookie'] = COOKIE
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


for wid in ('5370170890780692', '5369875984814718'):
    d = show(wid)['data']
    print('=' * 20, wid)
    print('RAW HTML TEXT:')
    print(repr(d.get('text')))
    print('RAW_TEXT:', repr(d.get('raw_text')))
    print('pics:', [p.get('large', {}).get('url') or p.get('url') for p in (d.get('pics') or [])])
    rt = d.get('retweeted_status')
    if rt:
        print('-- retweeted_status text repr:', repr(rt.get('text'))[:1200])
