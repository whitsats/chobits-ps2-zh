"""
Semantic Health Audit for data/translation_pc.jsonl:
Checks terminology consistency, banned translationese, and character speech patterns.
"""

import json
from pathlib import Path
import re

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

checks = [
    # Banned mistranslations & inconsistent terms
    ("李子", "Sumomo mistranslated as plum"),
    ("乐意亭", "Yorokonde mistranslated"),
    ("奇洛吉", "Tirol bakery mistranslated"),
    ("提洛尔", "Tirol bakery mistranslated"),
    ("休马君", "Chappi mistranslated"),
    ("关备校", "Seki prep school mistranslated"),
    ("关备考校", "Seki prep school mistranslated"),
    ("迪塔", "Dita should be unified to 狄塔 according to Tong Li Aizoban"),
    ("И", "Cyrillic button I"),
    ("Ж", "Cyrillic button Zh"),
    ("Зボタン", "Cyrillic button Z"),
    ("Ё", "Cyrillic button Yo"),
    ("Кボタン", "Cyrillic button K"),
]

print("=== 1. Banned Mistranslations & Inconsistencies Audit ===")
all_clean = True
for term, desc in checks:
    matches = [i for i, item in enumerate(lines) if term in item.get("pc_zh", "")]
    if matches:
        all_clean = False
        print(f"FAILED: Found {len(matches)} occurrences of '{term}' ({desc}) at indices {matches[:5]}")
    else:
        print(f"PASSED: '{term}' is 0 occurrences.")

if all_clean:
    print("\nAll banned mistranslations and raw controller symbols are completely clean (0 occurrences)!")

print("\n=== 2. Core Terminology Affirmation ===")
positive_terms = [
    ("喜乐乐", "Tirol Bakery (Official Tong Li)"),
    ("居酒屋「乐意之至」", "Yorokonde Izakaya (Official Tong Li)"),
    ("关预备校", "Seki Prep School"),
    ("空无一人的小镇", "Picture Book Title"),
    ("丝茉茉", "Sumomo"),
    ("查比", "Chappi"),
    ("狄塔", "Dita (Tong Li Aizoban)"),
    ("琴子", "Kotoko"),
    ("柚姬", "Yuzuki"),
]

for term, desc in positive_terms:
    count = sum(1 for item in lines if term in item.get("pc_zh", ""))
    print(f"Confirmed: '{term}' ({desc}) appears {count} times.")

print("\n=== 3. Chi Self-Reference Audit ===")
chi_issues = [i for i, item in enumerate(lines) if item.get("character") == "唧" and "小唧" in item.get("pc_zh", "")]
print(f"Chi speaking with '小唧': {len(chi_issues)}")
if chi_issues:
    for idx in chi_issues[:5]:
        print(f"  #{idx}: {lines[idx]['pc_zh']}")
else:
    print("PASSED: Chi never refers to herself as '小唧'.")
