import fitz
from pathlib import Path

out_dir = Path(".tmp/manga_evidence/vol1_minoru")
pdf_file = Path("E:/BackUp/Books/漫画/Chobits/Rxdntsx-acb_01.pdf")
doc = fitz.open(pdf_file)

page = doc[69]
pix = page.get_pixmap(dpi=120)
out_file = out_dir / f"page_70.png"
pix.save(str(out_file))

print("Saved page 70.")
