import sys, json
sys.path.insert(0, '/home/coordinate35/.hermes/skills/data-collection/weibo-monitoring/scripts')
import link_cache

rec1 = {
    "url": "https://video.weibo.com/show?fid=1034:5370204092563488",
    "sinaurl": "http://t.cn/AXTDKgbQ",
    "kind": "weibo_video",
    "title": "圣叹财经的微博视频",
    "author": "圣叹财经",
    "date": "2026-11-29 07:31:00",
    "extra": "时长3分2秒（182s），播放1472次；h5形态 https://h5.video.weibo.com/show/1034:5370204092563488；所在帖 5370492525742985",
}
rec2 = {
    "url": "https://h5.video.weibo.com/show/1034:5370204092563488",
    "sinaurl": "http://t.cn/AXTDKgbQ",
    "kind": "weibo_video",
    "title": "圣叹财经的微博视频",
    "author": "圣叹财经",
    "date": "2026-11-29 07:31:00",
    "extra": "时长3分2秒（182s）；原形 https://video.weibo.com/show?fid=1034:5370204092563488",
}
for r in (rec1, rec2):
    fn = getattr(link_cache, 'store', None)
    print('store ->', fn(r) if fn else 'NO store fn')
print('---- recheck')
for u in ("https://video.weibo.com/show?fid=1034:5370204092563488", "http://t.cn/AXTDKgbQ"):
    chk = getattr(link_cache, 'check', None)
    print(u, '->', chk(u) if chk else 'NO check fn')
