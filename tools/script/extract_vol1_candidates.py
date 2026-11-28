import fitz
from pathlib import Path

out_dir = Path(".tmp/manga_evidence/vol1")
out_dir.mkdir(parents=True, exist_ok=True)

pdf_file = Path("E:/BackUp/Books/漫画/Chobits/Rxdntsx-acb_01.pdf")
doc = fitz.open(pdf_file)

# Let's extract candidate pages: 35 to 80 (every 4 pages or key range)
candidates = [35, 38, 41, 45, 50, 55, 60, 68, 72, 76]

for pno in candidates:
    page = doc[pno]
    pix = page.get_pixmap(dpi=120)
    out_file = out_dir / f"page_{pno + 1}.png"
    pix.save(str(out_file))

print(f"Extracted {len(candidates)} candidate pages from Vol 1.")
