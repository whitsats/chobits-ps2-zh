import json
import sys
from pathlib import Path

def main():
    if len(sys.argv) < 3:
        print("Usage: dump_range.py <start> <end>")
        return 1
    start = int(sys.argv[1])
    end = int(sys.argv[2])

    inv_path = Path("local/script/translation-inventory.jsonl")
    with inv_path.open(encoding="utf-8") as f:
        inv = [json.loads(line) for line in f]

    out_file = Path(f"tools/script/dump_{start}_{end}.txt")
    with out_file.open("w", encoding="utf-8") as out:
        for idx in range(start, end + 1):
            if idx >= len(inv):
                break
            item = inv[idx]
            ja = item.get("ja") or ""
            lines = ja.split("\n")
            caps = []
            for l in lines:
                try:
                    b = l.encode("shift_jis")
                except UnicodeEncodeError:
                    b = l.encode("cp932", errors="replace")
                caps.append(len(b) // 2)
            out.write(f"{idx}: {repr(ja)} -> caps={caps}\n")

    print(f"Dumped {start} to {end} to {out_file}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
