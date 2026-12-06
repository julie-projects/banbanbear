"""部署前自動產生網頁字型。

掃描 public/ 裡所有 .html 用到的字，從 fonts/src/ 的源柔ゴシック來源字型
只抽出這些字，輸出成 public/fonts/*.woff2（每套約數十 KB）。
改了網頁文案不用手動處理，下次部署時會自動重新抽字。
"""
import glob
import pathlib
import sys

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "fonts" / "src"
OUT = ROOT / "public" / "fonts"
WEIGHTS = {  # 輸出檔名 : 來源字型
    "genjyuu-regular": "GenJyuuGothicL-Regular-zhTW.ttf",
    "genjyuu-bold": "GenJyuuGothicL-Bold-zhTW.ttf",
    "genjyuu-heavy": "GenJyuuGothicL-Heavy-zhTW.ttf",
}

text = set()
for path in glob.glob(str(ROOT / "public" / "**" / "*.html"), recursive=True):
    text |= set(pathlib.Path(path).read_text(encoding="utf-8"))
text |= set(chr(i) for i in range(0x20, 0x7F))  # 英數字與符號一律保留
text = "".join(sorted(c for c in text if ord(c) >= 0x20))

OUT.mkdir(parents=True, exist_ok=True)
for name, src in WEIGHTS.items():
    font = TTFont(SRC / src)
    cmap = font.getBestCmap()
    missing = sorted({c for c in text if ord(c) not in cmap and ord(c) > 0x7F})
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["*"]
    opts.hinting = False
    opts.desubroutinize = True
    sub = subset.Subsetter(opts)
    sub.populate(text=text)
    sub.subset(font)
    out = OUT / f"{name}.woff2"
    font.flavor = "woff2"
    font.save(out)
    print(f"{out.name}: {out.stat().st_size // 1024} KB")
    if missing:
        print(f"  字型裡沒有這些字（會改用系統字型顯示）：{''.join(missing)}")

print(f"共 {len(text)} 個字元")
sys.exit(0)
