import fitz
from pathlib import Path

out_dir = Path(".tmp/manga_evidence/vol1_shimizu")
pdf_file = Path("E:/BackUp/Books/漫画/Chobits/Rxdntsx-acb_01.pdf")
doc = fitz.open(pdf_file)

candidates = [149, 159, 169]
for pno in candidates:
    page = doc[pno]
    pix = page.get_pixmap(dpi=120)
    out_file = out_dir / f"page_{pno + 1}.png"
    pix.save(str(out_file))

print("Saved pages 150, 160, 170.")
