import json

p = '/home/coordinate35/hermes_data/weibo_data/wb_verify_5370170890780692.json'
d = json.load(open(p))
print('TOP KEYS:', list(d.keys()))
for k, v in d.items():
    if isinstance(v, (dict, list)):
        print(f'{k}: <{type(v).__name__}> keys/len={list(v.keys())[:30] if isinstance(v, dict) else len(v)}')
    else:
        s = str(v)
        print(f'{k} = {s[:400]}')

show = d.get('show') or d.get('data') or {}
if isinstance(show, dict):
    print('\n--- show sub ---')
    for k, v in show.items():
        if isinstance(v, (dict, list)):
            if k == 'user':
                print('user.screen_name =', v.get('screen_name'))
            elif k == 'retweeted_status':
                print('retweeted_status.id =', v.get('id'), '| user =', (v.get('user') or {}).get('screen_name'))
                print('  rt.source =', v.get('source'), '| pics =', len(v.get('pics') or []))
            else:
                print(f'{k}: <{type(v).__name__}> len={len(v)}')
        else:
            print(f'{k} = {str(v)[:400]}')
