"""
Scan PDFs using EasyOCR to locate key characters and store exact page evidence.
"""

import fitz
import easyocr
from pathlib import Path

# Initialize reader for Traditional and Simplified Chinese
print("Initializing EasyOCR reader (ch_tra, ch_sim, en)...")
reader = easyocr.Reader(['ch_tra', 'en'], gpu=False)
print("EasyOCR reader initialized.")

# Target keywords to locate
targets = {
    "新保": ("新保弘", 1),
    "絲茉茉": ("丝茉茉", 1),
    "すもも": ("丝茉茉", 1),
    "清水": ("清水多香子", 1),
    "日比谷": ("日比谷千岁", 1),
    "稔": ("国分寺稔", 2),
    "柚姬": ("柚姬", 2),
    "裕美": ("大村裕美", 2),
    "植田": ("植田弘康", 3),
    "喜樂樂": ("喜乐乐蛋糕店", 3),
    "琴子": ("琴子", 4),
    "小島": ("小岛良由起", 4),
}

pdf_dir = Path("E:/BackUp/Books/漫画/Chobits")

def scan_vol_for_terms(vol_num, search_terms, max_pages=60):
    pdf_file = pdf_dir / f"Rxdntsx-acb_{vol_num:02d}.pdf"
    doc = fitz.open(pdf_file)
    print(f"\nScanning Vol {vol_num} ({len(doc)} pages)...")

    found = {}
    for pno in range(min(max_pages, len(doc))):
        page = doc[pno]
        pix = page.get_pixmap(dpi=100) # Fast OCR scale
        img_bytes = pix.tobytes("png")
        
        result = reader.readtext(img_bytes, detail=0)
        full_page_text = "".join(result)

        for term in search_terms:
            if term not in found and term in full_page_text:
                found[term] = (pno + 1, full_page_text[:100])
                print(f"  [FOUND] '{term}' on Page {pno + 1}!")

        if len(found) == len(search_terms):
            break

    return found

if __name__ == "__main__":
    # Test on Vol 1 first
    v1_terms = ["新保", "絲茉茉", "清水", "日比谷"]
    scan_vol_for_terms(1, v1_terms, max_pages=80)
