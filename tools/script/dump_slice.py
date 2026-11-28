import json
from pathlib import Path

def dump_range(start_idx, end_idx, outfile):
    inv_path = Path("local/script/translation-inventory.jsonl")
    with inv_path.open(encoding="utf-8") as f:
        inv = [json.loads(line) for line in f]

    out_path = Path(outfile)
    with out_path.open("w", encoding="utf-8") as f:
        for i in range(start_idx, end_idx + 1):
            item = inv[i]
            orig_ja = item.get("ja") or ""
            lines = orig_ja.split("\n")
            caps = []
            for l in lines:
                try:
                    b = l.encode("shift_jis")
                except UnicodeEncodeError:
                    b = l.encode("cp932", errors="replace")
                caps.append(len(b) // 2)
            f.write(f"{i}: {repr(orig_ja)} -> caps={caps}\n")
    print(f"Dumped {start_idx} ~ {end_idx} to {outfile}")

if __name__ == "__main__":
    import sys
    s = int(sys.argv[1])
    e = int(sys.argv[2])
    out = sys.argv[3]
    dump_range(s, e, out)
