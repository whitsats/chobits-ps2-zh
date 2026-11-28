import fitz
from pathlib import Path

out_dir = Path(".tmp/manga_samples")
out_dir.mkdir(parents=True, exist_ok=True)

pdf_path = Path("E:/BackUp/Books/漫画/Chobits/Rxdntsx-acb_01.pdf")
doc = fitz.open(pdf_path)

# Extract Page 9 (index 8) and Page 28 (index 27)
pages_to_extract = [8, 27]
for pno in pages_to_extract:
    page = doc[pno]
    pix = page.get_pixmap(dpi=150)
    out_file = out_dir / f"vol1_page_{pno + 1}.png"
    pix.save(str(out_file))
    print(f"Saved: {out_file} (size: {pix.width}x{pix.height})")
