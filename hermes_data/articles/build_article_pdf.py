#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把文章 markdown（article-archive 格式：标题/元信息/正文/图注/尾注）转为 PDF。
用法: python3 build_article_pdf.py [文章.md]
默认转换: ~/hermes_data/articles/潘功胜_深刻认识中国金融结构变迁_求是2026年第18期_20260916.md
输出: 同目录同名 .pdf ｜ 依赖: reportlab + wqy 字体（~/hermes_data/rl-venv）
"""
import os
import re
import sys
import html

DEFAULT_SRC = "/home/coordinate35/hermes_data/articles/潘功胜_深刻认识中国金融结构变迁_求是2026年第18期_20260916.md"
SRC = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SRC
if not os.path.exists(SRC):
    print("SRC_NOT_FOUND:", SRC)
    sys.exit(1)
PDF_PATH = os.path.splitext(SRC)[0] + ".pdf"

# ---------------- 解析 markdown ----------------
meta = []
blocks = []  # (kind, text): title/head/sub/p/cap/note
with open(SRC, encoding="utf-8") as f:
    lines = f.read().split("\n")

for ln in lines:
    s = ln.strip()
    if not s:
        continue
    if s.startswith("# ") and not blocks and not meta:
        blocks.append(("title", s[2:].strip()))
    elif s.startswith(">"):
        meta.append(s[1:].strip().replace("**", ""))
    elif s == "---":
        continue
    elif s.startswith("**") and s.endswith("**") and len(s) > 4:
        blocks.append(("head", s.strip("*").strip()))
    elif s.startswith("!["):
        _m = re.match(r"^!\[[^\]]*\]\(([^)]+)\)$", s)
        blocks.append(("img", _m.group(1)) if _m else ("p", s))
    elif s.startswith("［图注］"):
        blocks.append(("cap", s))
    elif s.startswith("*——") and s.endswith("*"):
        blocks.append(("note", s.strip("*").strip()))
    elif re.match(r"^第[一二三四五六]，", s):
        blocks.append(("sub", s))
    else:
        blocks.append(("p", s))

print("blocks:", len(blocks), " meta lines:", len(meta))

# ---------------- reportlab ----------------
try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import cm
    from reportlab.lib import colors
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether, Image
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from PIL import Image as PILImage
except Exception as e:  # noqa
    print("REPORTLAB_MISSING:", e)
    sys.exit(2)

# ---- 补齐 ReportLab 中文避头标点集（原生漏掉全角逗号/叹号/问号等；2026-10-08）----
try:
    from reportlab.lib import textsplit as _ts
    from reportlab.platypus import paragraph as _pp
    _KINSOKU_EXTRA = "\uff0c\uff01\uff1f\uff1b\uff1a\uff0e\u201d\u2019"  # ，！？；：．"'
    _ts.ALL_CANNOT_START = _ts.ALL_CANNOT_START + _KINSOKU_EXTRA
    _pp.ALL_CANNOT_START = _pp.ALL_CANNOT_START + _KINSOKU_EXTRA
    print("[kinsoku] extended:", len(_KINSOKU_EXTRA), "chars")
except Exception as _e:
    print("[kinsoku] patch skip:", _e)

all_texts = meta + [t for k, t in blocks if k != "img"]
TEST_SET = {ord(c) for t in all_texts for c in t if ord(c) > 127}
print("non-ASCII charset size:", len(TEST_SET))

FONT = None
SYM = None          # 表情符号回退字体名（仅用于主字体缺字形的字符）
MISSING = set()     # 主字体缺失、由 SYM 渲染的字符
SYM_MAP = {}        # 字符 → 实际回退字体名（多字体回退，2026-12-27）
SYM_PATH = "/usr/share/fonts/truetype/noto/NotoSansSymbols2-Regular.ttf"
SYM_PATHS = [SYM_PATH, os.path.expanduser("~/hermes_data/fonts/emoji_subset_1f99f.ttf")]
CANDIDATES = [
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
    "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
    "/usr/share/fonts/truetype/arphic/uming.ttc",
]


def _sym_cmap():
    """注册符号回退字体并返回 [(字体名, cmap)]（失败返回空列表）。"""
    out = []
    for _i, _sp in enumerate(SYM_PATHS):
        if not os.path.exists(_sp):
            continue
        try:
            _nm = "SYMFB" if _i == 0 else f"SYMFB{_i}"
            pdfmetrics.registerFont(TTFont(_nm, _sp))
            _c = getattr(pdfmetrics.getFont(_nm).face, "charToGlyph", {}) or {}
            out.append((_nm, _c))
        except Exception:
            continue
    return out


for _i, _p in enumerate(CANDIDATES):
    if not os.path.exists(_p):
        continue
    try:
        _name = f"CJK{_i}"
        pdfmetrics.registerFont(TTFont(_name, _p))
        _cmap = getattr(pdfmetrics.getFont(_name).face, "charToGlyph", {}) or {}
        _missing = sorted(chr(c) for c in TEST_SET if c not in _cmap)
        if _missing:
            # 少量表情/符号缺字形 → 回退到符号字体（2026-11-28；2026-12-27 支持多字体）
            _sf = _sym_cmap()
            if _sf:
                _still = [c for c in _missing if not any(ord(c) in _cm for _, _cm in _sf)]
                if not _still:
                    FONT, SYM, MISSING = _name, _sf[0][0], set(_missing)
                    SYM_MAP = {c: next(nm for nm, _cm in _sf if ord(c) in _cm) for c in _missing}
                    print(f"[font] OK {_p} (CJK) + 符号回退 (fallback: {''.join(_missing)})")
                    break
            print(f"[font] skip {_p}: missing {''.join(_missing)[:50]}")
            continue
        FONT = _name
        print(f"[font] OK {_p} (full charset covered)")
        break
    except Exception as e:
        print(f"[font] fail {_p}: {e}")
if not FONT:
    print("PDF_FONT_FAIL")
    sys.exit(3)


def esc(t):
    """HTML 转义；主字体缺失的字符用符号字体 inline 包裹。"""
    s = html.escape(t)
    for _ch in MISSING:
        if _ch in s:
            _fn = SYM_MAP.get(_ch) or SYM
            s = s.replace(_ch, f'<font name="{_fn}">{_ch}</font>')
    return s

# ---------------- 样式与文档 ----------------
TITLE = ParagraphStyle("t", fontName=FONT, fontSize=17, leading=24, alignment=1,
                       textColor=colors.HexColor("#1a1a1a"), spaceAfter=8)
META = ParagraphStyle("m", fontName=FONT, fontSize=8.5, leading=13.5,
                      textColor=colors.HexColor("#666666"), spaceAfter=1.5)
HEAD = ParagraphStyle("h", fontName=FONT, fontSize=12.5, leading=19,
                      textColor=colors.HexColor("#1f3b57"), spaceBefore=10, spaceAfter=5)
BODY = ParagraphStyle("b", fontName=FONT, fontSize=10, leading=16,
                      textColor=colors.HexColor("#222222"), firstLineIndent=20, spaceAfter=4.5,
                      wordWrap="CJK")
SUB = ParagraphStyle("s", parent=BODY, firstLineIndent=0, spaceBefore=3, spaceAfter=3)
CAP = ParagraphStyle("c", fontName=FONT, fontSize=8.8, leading=13.5,
                     textColor=colors.HexColor("#777777"), alignment=1, spaceAfter=8)
NOTE = ParagraphStyle("n", fontName=FONT, fontSize=8.5, leading=13,
                      textColor=colors.HexColor("#888888"), alignment=1, spaceBefore=5)

story = []
for kind, text in blocks:
    if kind == "title":
        story.append(Paragraph(esc(text), TITLE))
    elif kind == "head":
        story.append(Paragraph(esc(text), HEAD))
    elif kind == "sub":
        story.append(Paragraph(esc(text), SUB))
    elif kind == "img":
        _ipath = text if os.path.isabs(text) else os.path.join(os.path.dirname(os.path.abspath(SRC)), text)
        if os.path.exists(_ipath):
            _iw, _ih = PILImage.open(_ipath).size
            _w = 12.0 * cm
            _h = _w * _ih / _iw
            if _h > 12.0 * cm:
                _h = 12.0 * cm
                _w = _h * _iw / _ih
            story.append(Spacer(1, 6))
            story.append(Image(_ipath, width=_w, height=_h, hAlign="CENTER"))
        else:
            print("[img] MISSING:", _ipath)
    elif kind == "cap":
        story.append(Paragraph(esc(text), CAP))
    elif kind == "note":
        story.append(HRFlowable(width="100%", thickness=0.5,
                                color=colors.HexColor("#cccccc"), spaceBefore=10, spaceAfter=6))
        story.append(Paragraph(esc(text), NOTE))
    else:
        story.append(Paragraph(esc(text), BODY))
# 章节标题与后段保持同页（防“标题孤行”）
_wrapped = []
_j = 0
while _j < len(story):
    _el = story[_j]
    _is_head = (isinstance(_el, Paragraph)
                and getattr(getattr(_el, "style", None), "name", "") == "h")
    _is_img = isinstance(_el, Image)
    # 标题 + 图 + 图注 三者同页（防标题落页底、图在次页）；跳过图前 Spacer
    _k = _j + 1
    while _k < len(story) and isinstance(story[_k], Spacer):
        _k += 1
    if _is_head and _k < len(story) and isinstance(story[_k], Image):
        _grp = story[_j:_k + 1]
        _j = _k + 1
        if (_j < len(story) and isinstance(story[_j], Paragraph)
                and getattr(getattr(story[_j], "style", None), "name", "") == "c"):
            _grp.append(story[_j])
            _j += 1
        _wrapped.append(KeepTogether(_grp))
        continue
    if (_is_head or _is_img) and _j + 1 < len(story) and isinstance(story[_j + 1], Paragraph):
        _wrapped.append(KeepTogether([_el, story[_j + 1]]))
        _j += 2
        continue
    _wrapped.append(_el)
    _j += 1
story = _wrapped

# 元信息块+分隔线 插到标题之后
new_story = [story[0]]
new_story.append(Spacer(1, 2))
for m in meta:
    new_story.append(Paragraph(esc(m), META))
new_story.append(HRFlowable(width="100%", thickness=0.7,
                            color=colors.HexColor("#999999"), spaceBefore=4, spaceAfter=8))
new_story.extend(story[1:])
story = new_story


# ---- 页脚/标题元信息：从 md 元信息块推导（2026-10-08 改造，原为硬编码单篇文章）----
AUTHOR = ""
SOURCE = ""
DOC_TITLE = blocks[0][1] if blocks and blocks[0][0] == "title" else ""
for _m in meta:
    if _m.startswith("作者：") and not AUTHOR:
        AUTHOR = _m.split("：", 1)[1].split("（")[0].strip()
    if _m.startswith("发布方：") and not AUTHOR:
        AUTHOR = _m.split("：", 1)[1].split("（")[0].strip()
    if _m.startswith("来源：") and not SOURCE:
        SOURCE = _m.split("：", 1)[1].split("（")[0].split("·")[0].strip()
FOOTER_TXT = " · ".join(_x for _x in (AUTHOR, SOURCE) if _x) or "Hermes 归档"


def footer(canv, doc):
    canv.saveState()
    canv.setFont(FONT, 7.5)
    canv.setFillColor(colors.HexColor("#999999"))
    canv.drawCentredString(A4[0] / 2, 1.0 * cm,
                           f"{FOOTER_TXT} · 第 {doc.page} 页")
    canv.restoreState()


doc = SimpleDocTemplate(PDF_PATH, pagesize=A4,
                        leftMargin=2.0 * cm, rightMargin=2.0 * cm,
                        topMargin=1.8 * cm, bottomMargin=1.8 * cm,
                        title=DOC_TITLE,
                        author=AUTHOR or "Hermes")
try:
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
except Exception as e:
    print("PDF_FAIL:", e)
    sys.exit(4)
print("PDF_OK:", PDF_PATH)
print("PARA/HEAD/CAP counts:", len(blocks))
