import requests, re
ua = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
r = requests.get("https://m.weibo.cn/status/5376307575653776?_=2", headers={"User-Agent": ua}, timeout=30)
t = r.text
print("status", r.status_code, "len", len(t))
for s in ["水循环系统性建设", "我们殷切期待", "保护好自己", "抱抱", "祈祷", "戴日科律师", "资本论第三卷"]:
    print(s, t.count(s))
# check 展开全文
print("展开全文", t.count("展开全文"), "查看全文", t.count("查看全文"))
