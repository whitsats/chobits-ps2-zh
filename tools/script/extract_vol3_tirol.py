import fitz
from pathlib import Path

out_dir = Path(".tmp/manga_evidence/vol3_tirol")
out_dir.mkdir(parents=True, exist_ok=True)

pdf_file = Path("E:/BackUp/Books/漫画/Chobits/Rxdntsx-acb_03.pdf")
doc = fitz.open(pdf_file)

candidates = [14, 19, 24, 29]
for pno in candidates:
    page = doc[pno]
    pix = page.get_pixmap(dpi=120)
    out_file = out_dir / f"page_{pno + 1}.png"
    pix.save(str(out_file))

print("Saved candidate pages from Vol 3.")
