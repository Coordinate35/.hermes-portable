import sys, os, json
sys.path.insert(0, os.path.expanduser("~/.hermes/scripts"))
from importlib.machinery import SourceFileLoader

# link_cache 模块直接 import（scripts 目录）
sys.path.insert(0, os.path.expanduser("~/.hermes/skills/data-collection/weibo-monitoring/scripts"))
import link_cache

payload = {
    "url": "http://t.cn/AXHhCrvJ",
    "sinaurl": None,
    "kind": "weibo_video",
    "title": "卢麒元 | 2026.11.27-29日微博整理  资本殖民的时代该结束了/水循环系统性建设的重要性 / 运用AI构建强大的国家资管",
    "author": "麒元视界",
    "date": "2026-11-30T14:54:54+08:00",
    "extra": "video.weibo.com fid=1034:5370965505540227；时长 454.856s；播放 4568",
}
link_cache.store(payload)

# 补登第二个别名
p2 = dict(payload)
p2["url"] = "https://video.weibo.com/show?fid=1034:5370965505540227"
p2["sinaurl"] = "http://t.cn/AXHhCrvJ"
link_cache.store(p2)
print("stored")
