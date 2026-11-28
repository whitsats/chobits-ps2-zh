import json
from pathlib import Path

def sample_ranges(ranges):
    path = Path("data/translation_pc.jsonl")
    lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

    for start, end in ranges:
        print(f"\n==================== Range {start} - {end} ====================")
        for i in range(start, min(end, len(lines))):
            item = lines[i]
            ja = item["ja"].replace("\n", " / ")
            pc_zh = item["pc_zh"].replace("\n", " / ")
            char = item.get("character") or "None"
            print(f"#{i} [{char}]")
            print(f"  JA: {ja}")
            print(f"  ZH: {pc_zh}")

if __name__ == "__main__":
    # Sample different story blocks
    sample_ranges([
        (261, 280),
        (500, 515),
        (1000, 1015),
        (2500, 2515),
        (5000, 5015),
        (10000, 10015),
    ])
