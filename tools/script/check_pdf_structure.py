import fitz
from pathlib import Path

pdf_path = Path("E:/BackUp/Books/漫画/Chobits/Rxdntsx-acb_01.pdf")
doc = fitz.open(pdf_path)

print(f"Total pages in Vol 1: {len(doc)}")
sample_pages = [0, 8, 24, 27]

for pno in sample_pages:
    page = doc[pno]
    text = page.get_text()
    images = page.get_images()
    print(f"\n--- Page {pno + 1} (PDF Page {pno}) ---")
    print(f"Text length: {len(text)}")
    print(f"Images count: {len(images)}")
    if text.strip():
        print("Text preview:")
        print(text[:200])
