import json

vj = json.load(open('/home/coordinate35/hermes_data/weibo_data/wb_verify_5370170890780692.json'))
rt = vj['retweeted_status']
own = vj['raw_text']
rt_text = rt['long_text'].strip()

head = ('**@卢麒元 · 新微博 · 11-28 10:12:55 · 华为Mate XT 非凡大师**'
        '（转27 · 评11 · 赞91）')
summary = ('📌 总结\n'
           '为国常会定调资本市场点赞，重申「三本」框架——国家资本主导、社会资本基础、金融资本补充；'
           '期待国资不只在家门口平替美王企，更要走出国门博弈，重建金融主体性。')
body = '📄 完整原文\n' + own
rt_block = ('【转发 @新浪证券 原文】（2026-11-27 14:41:05）\n' + rt_text)
notes = (
    '📎 注\n'
    '- 本条为附评论转发：被转帖＝@新浪证券「国常会中午发稿谈资本市场」（11-27 14:41:05，ID 5369875984814718，'
    '其配图 1 张为财经题图，非文章插图）；该帖此前未推送，全文已随上附。\n'
    '- 微博端原样止于「…金融强国的。」，三源一致：show `raw_text`／extend `long_text`／pc `longtext` 逐字节相同；'
    '渲染页两副本（`/status`、`/detail`，`?_=2`）展开全文、查看全文、查看更多、全文计数均为 0。\n'
    '- 头行互动数取自捕获快照（10:15 轮）；归档 md＋PDF（含转发对象配图，图注标明系通用题图）已存 '
    '`~/hermes_data/weibo_data/articles/`，随本条附 PDF。'
)

draft = '\n\n'.join([head, summary, body, rt_block, notes]) + '\n'
open('/home/coordinate35/hermes_data/weibo_data/draft_5370170890780692.md', 'w', encoding='utf-8').write(draft)
print('own_len =', len(own))
print('rt_len  =', len(rt_text))
print('draft written', len(draft))
print('----')
print(draft)
