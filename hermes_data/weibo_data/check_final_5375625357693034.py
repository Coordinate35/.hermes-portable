import json, re

final = open('/home/coordinate35/hermes_data/weibo_data/final_5375625357693034.md', encoding='utf-8').read()
blocks = re.findall(r'📄 完整原文\n(.+?)\n\n📎 注', final, re.S)
print("blocks:", len(blocks))
ids = ["5375625357693034", "5375626283587319"]
ok = True
for b, wid in zip(blocks, ids):
    vj = json.load(open(f'/home/coordinate35/hermes_data/weibo_data/wb_verify_{wid}.json', encoding='utf-8'))
    base = vj.get('raw_text') or (vj.get('text_stripped') or '').rstrip()
    same = (b == base)
    print(wid, "len", len(b), "base", len(base), "IDENTICAL" if same else "MISMATCH")
    if not same:
        ok = False
        n = min(len(b), len(base))
        for i in range(n):
            if b[i] != base[i]:
                print("  first diff at", i, repr(b[max(0,i-30):i+30]), "|", repr(base[max(0,i-30):i+30]))
                break
        else:
            print("  tail:", repr(b[n-30:]), "|", repr(base[n-30:]))
print("ALL_OK", ok)
