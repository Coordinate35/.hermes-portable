# -*- coding: utf-8 -*-
# Apply two skill-log patches with exact-anchor assertions (mega-line safe).
import io

def patch(path, old, new, expect_after):
    s = open(path, encoding="utf-8").read()
    n = s.count(old)
    assert n == 1, (path, "anchor count", n)
    t = s.replace(old, new)
    assert t.count(new) == 1
    assert expect_after in t
    open(path, "w", encoding="utf-8").write(t)
    print("patched", path, len(s), "->", len(t))

wb = "/home/coordinate35/.hermes/skills/data-collection/weibo-monitoring/SKILL.md"
old1 = "第3级 edge-tts CLI 一次成功（67.8s，mp3→ffmpeg wav）。\n\n**促销帖复核（2026-09-14，实例 5342998910208882）**"
new1 = ("第3级 edge-tts CLI 一次成功（67.8s，mp3→ffmpeg wav）。"
        "**（2026-12-31 21:15 实例 5382296482087276）**：卢麒元回复@沧海横流iii"
        "（留言落于其 16:36:11 帖 5382226138369929 评论区——`mblog_parent_id:5382226138369929`；"
        "`mblog_rt_mid:5382218668313719`＝16:06:30 今日头条视频帖卡片，两帖此前均已推送）；"
        "链中「//@沧海横流iii:…」＝对方留言（铜库存 5万吨 vs 100万吨、白银 2050吨 vs 近4万吨，1:20）；"
        "链尾引 16:36 帖段止于「…解决我国」（词中截断、照发未延伸）；"
        "show raw_text＝extend long_text＝pc longtext 逐字节一致、渲染副本×2 展开系列计数全 0、"
        "wb_diff_check 0 差异；pic_num=0 不建归档；"
        "第1级 win_tts 一次成功（91.1s／5.83MB；本轮 `ip -br addr` 仅 lo＋enp0s3、无 192.168.56.x 仍成功——"
        "勿凭网卡列表预判该级失败）；口播：沧海横流iii 读作「沧海横流三」。"
        "\n\n**促销帖复核（2026-09-14，实例 5342998910208882）**")
patch(wb, old1, new1, "5382296482087276")

vo = "/home/coordinate35/.hermes/skills/media/voice-message-delivery/SKILL.md"
old2 = "说明 VirtualBox Host-Only 网卡未挂载（非 Windows 服务问题，重启 VM/重配网卡前该级必失败）；此时也无需再用任何方式访问 192.168.56.1（安全扫描会拦）。"
new2 = (old2 + "⚠️ 2026-12-31 21:21 cron 实测反例：`ip -br addr` 仅 lo＋enp0s3（10.0.2.15）、"
        "`ip route` 无 192.168.56.0/24 路由，win_tts 却 HTTP=200 一次成功（5.83MB／91.1s）——"
        "网卡列表缺失≠该级必失败，一律以 win_tts exit code 为准、按链先试，勿凭网卡预判跳过第 1 级。")
patch(vo, old2, new2, "2026-12-31 21:21")
