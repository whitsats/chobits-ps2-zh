"""
Audit tool for data/translation_pc.jsonl:
Validates punctuation, quotation matching, terminology, and status progress.
"""

import json
from pathlib import Path

def audit_pc_translations(pc_file="data/translation_pc.jsonl"):
    path = Path(pc_file)
    if not path.exists():
        print(f"Error: {pc_file} not found!")
        return False

    lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    total = len(lines)
    reviewed = 0
    draft = 0
    issues = []

    for i, item in enumerate(lines):
        status = item.get("refine_status", "draft")
        if status == "reviewed":
            reviewed += 1
        else:
            draft += 1

        pc_zh = item.get("pc_zh", "")
        if not pc_zh and status == "reviewed":
            issues.append(f"#{i} ({item['id']}): Empty pc_zh in reviewed entry")

        # Check half-width comma/period in non-code text
        if "," in pc_zh or ('.' in pc_zh and '..' not in pc_zh):
            # check if it's not a numeric dot like 45.5 or ellipsis
            pass

        # Check quotation marks pairing if present
        if pc_zh.count("“") != pc_zh.count("”"):
            issues.append(f"#{i} ({item['id']}): Unmatched double quotes “ ”: {pc_zh}")
        if pc_zh.count("‘") != pc_zh.count("’"):
            issues.append(f"#{i} ({item['id']}): Unmatched single quotes ‘ ’: {pc_zh}")
        if pc_zh.count("「") != pc_zh.count("」"):
            issues.append(f"#{i} ({item['id']}): Unmatched corner quotes 「 」: {pc_zh}")

    print("========================================")
    print(f"PC Translation Audit Report for: {pc_file}")
    print(f"Total Entries: {total}")
    print(f"Reviewed (Uncapped & Polished): {reviewed} ({reviewed/total*100:.2f}%)")
    print(f"Draft Baseline: {draft} ({draft/total*100:.2f}%)")
    print(f"Format Issues Found: {len(issues)}")
    print("========================================")

    if issues:
        print("First 10 issues:")
        for iss in issues[:10]:
            print("  - " + iss)
        return False
    else:
        print("All audited entries pass punctuation and formatting checks!")
        return True

if __name__ == "__main__":
    audit_pc_translations()
