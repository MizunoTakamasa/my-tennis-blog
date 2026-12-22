# 使い方（blogフォルダで実行）:
#   python replace_affiliate.py tennis-1208-lesson-feed-drill-rackethead-forehand.md
# 各記事の中で「球出し機」を含むアフィリエイト枠だけを new_affiliate.html に置き換えます。
import re, sys, pathlib
here = pathlib.Path(__file__).parent
new = (here / "new_affiliate.html").read_text(encoding="utf-8").strip()
pat = re.compile(r'<table border="0" cellpadding="0" cellspacing="0"><tr><td><div style="border:1px solid #95a5a6;.*?</p></td></tr></table>', re.S)
for name in sys.argv[1:]:
    p = pathlib.Path(name)
    s = p.read_text(encoding="utf-8")
    hits = [m for m in pat.finditer(s) if "球出し機" in m.group(0) or "ボールマシン" in m.group(0)]
    if not hits:
        print(name, ": 該当なし（変更しません）"); continue
    for m in reversed(hits):
        s = s[:m.start()] + new + s[m.end():]
    p.write_text(s, encoding="utf-8", newline="")
    print(name, ":", len(hits), "件を置き換えました")
