import json

base = "/home/coordinate35/hermes_data/weibo_data/wb_verify_5373907703957060.json"
d = json.load(open(base))
raw = d["raw_text"]
norm = raw.replace("http://t.cn/AXHjW1M6", "评论配图")
d["raw_text"] = norm
np = "/home/coordinate35/hermes_data/weibo_data/wb_verify_5373907703957060.norm.json"
json.dump(d, open(np, "w"), ensure_ascii=False, indent=1)
print("RAW :", raw)
print("LEN :", len(norm))
