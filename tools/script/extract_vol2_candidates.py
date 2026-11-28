import fitz
from pathlib import Path

out_dir = Path(".tmp/manga_evidence/vol2")
out_dir.mkdir(parents=True, exist_ok=True)

pdf_file = Path("E:/BackUp/Books/漫画/Chobits/Rxdntsx-acb_02.pdf")
doc = fitz.open(pdf_file)

# Vol 2 candidate pages
candidates = [5, 10, 15, 20, 25, 30, 35, 45, 55, 65]
for pno in candidates:
    page = doc[pno]
    pix = page.get_pixmap(dpi=120)
    out_file = out_dir / f"vol2_page_{pno + 1}.png"
    pix.save(str(out_file))

print(f"Extracted {len(candidates)} candidate pages from Vol 2.")
