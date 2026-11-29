import json

d = json.load(open('/home/coordinate35/hermes_data/weibo_data/wb_verify_5370557463003874.json'))
raw = d['raw_text']
rt = d['retweeted_status']
rt_author = rt['user']
rt_time = rt['created_at']
rt_text = "卢麒元教授提出的“三三理论”让人豁然开朗！国家资本管跨周期，社会资本稳就业，金融资本做补充；同时平衡国家需得、资本利得与劳动所得。不走极端，坚持中庸之道，才是大国治理的最高境界。值得反复细品！#热点聚焦##微博视频精选大赏# 圣叹财经的微博视频"

print('评论字数:', len(raw))
print('转发对象字数:', len(rt_text))

draft = f"""**@卢麒元 · 新微博 · 11-29 11:49:01 · 来源：华为Mate XT 非凡大师**（转10 · 评2 · 赞40）

📌 总结：附评论转发 @圣叹财经。卢麒元评论「师华以治华」：国家资本是老一辈革命家的政治遗产，但国家资管尚未完成理论构建与组织建设（缺国储委、平准基金），主张以 AI 建覆盖全球的国家资管能力、民间学华为先行；判断明年全球经济进入世纪性大混乱，宜先做基础性准备。

📄 完整原文
{raw}

【转发 @{rt_author} 原文】
{rt_text}

📎 注：本条为附评论转发（repost_type=3），评论即帖子自身全文（{len(raw)} 字，show / extend / pc longtext 三源逐字节一致；渲染副本×2、展开全文系列计数全 0）。转发对象＝@{rt_author} 2026-11-29 07:31:00 发布（来源：微博视频号），此前未推送，原文见上块。转发对象附 1 条视频《圣叹财经的微博视频》，时长 3 分 02 秒、播放 1472 次，链接 https://video.weibo.com/show?fid=1034:5370204092563488 （t.cn/AXTDKgbQ → h5.video.weibo.com，均 HTTP 200，已入 link_cache）。

MEDIA:/tmp/weibo_voice.wav
"""

open('/tmp/draft_weibo_5370557463003874.md','w').write(draft)
print('draft written', len(draft))
