import fitz
from pathlib import Path

out_dir = Path(".tmp/manga_evidence/vol2")
pdf_file = Path("E:/BackUp/Books/漫画/Chobits/Rxdntsx-acb_02.pdf")
doc = fitz.open(pdf_file)

for pno in range(68, 76):
    page = doc[pno]
    pix = page.get_pixmap(dpi=120)
    out_file = out_dir / f"page_{pno + 1}.png"
    pix.save(str(out_file))

print("Saved pages 69-76 of Vol 2.")
