import requests

u = "https://wx2.sinaimg.cn/large/00a1F1r6gy1ijtloo0oclj30u02ss7p1.jpg"
r = requests.get(u, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://weibo.com/"}, timeout=25)
print(r.status_code, r.headers.get("Content-Type"), len(r.content))
open("/home/coordinate35/hermes_data/weibo_data/_imgcheck_5373907703957060.jpg", "wb").write(r.content)
