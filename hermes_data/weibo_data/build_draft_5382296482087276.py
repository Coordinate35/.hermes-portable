# -*- coding: utf-8 -*-
import json

WB_ID = "5382296482087276"
VERIFY = "/home/coordinate35/hermes_data/weibo_data/wb_verify_%s.json" % WB_ID
OUT = "/home/coordinate35/hermes_data/weibo_data/draft_%s.md" % WB_ID

with open(VERIFY, "r", encoding="utf-8") as f:
    v = json.load(f)

raw = v["raw_text"]

summary = ("📌 总结：卢麒元回复@沧海横流iii 关于中美铜、银战略库存 1:20 悬殊（「没有库存，就没有定价权」）的留言："
           "国储委迟迟不能建立、国储之议噤若寒蝉，说到底就是资本流向——有人不让外汇回归祖国，并追问谁在支撑美股和美债；"
           "我国资本总量严重不足、长时间严重通缩；教员对特定阶层的理解是深刻的，斯大林的大清洗并非毫无道理——"
           "去殖除阀削藩，刻不容缓。")

note = ("📎 注：本条为回复链帖，回复@沧海横流iii——其留言落于卢麒元 16:36:11 帖（5382226138369929，此前已推送过）评论区"
        "（analysis_extra mblog_parent_id:5382226138369929）。帖内转发卡片＝其本人 16:06:30「网页链接」今日头条视频帖"
        "（5382218668313719，此前已推送过，不重复附）。链中「//@沧海横流iii:…」段＝对方留言原文（铜库存 5万吨 vs 100万吨、"
        "白银 2050吨 vs 近 4万吨）；「//@卢麒元:…」段＝其本人 16:36:11 帖的帖文本，微博端止于「…解决我国」（词中截断、"
        "原样照发未延伸，完整版见 16:36 帖）。三源核验：show raw_text＝extend long_text＝pc longtext 逐字节一致；"
        "渲染副本×2（status／detail）非访客墙、展开全文／查看全文／查看更多／全文计数全 0。pic_num=0，无配图、不建归档。"
        "互动数为捕获时快照（转 0 · 评 0 · 赞 0）。")

header = "**@卢麒元 · 新微博 · 12-31 21:15:41 · 华为Mate XT 非凡大师**（转 0 · 评 0 · 赞 0）"

draft = header + "\n\n" + summary + "\n\n📄 完整原文\n" + raw + "\n\n" + note + "\n"

with open(OUT, "w", encoding="utf-8") as f:
    f.write(draft)

print("written:", OUT, len(draft), "chars; raw_text len:", len(raw))
