import json
from pathlib import Path

def main():
    inv_path = Path("local/script/translation-inventory.jsonl")
    with inv_path.open(encoding="utf-8") as f:
        inv = [json.loads(line) for line in f]

    out_path = Path("local/script/dump_2701_3000.txt")
    with out_path.open("w", encoding="utf-8") as f:
        for idx in range(2701, 3001):
            if idx >= len(inv):
                break
            item = inv[idx]
            ja = item.get("ja", "")
            lines = ja.split("\n")
            caps = [len(l.encode("shift_jis")) // 2 for l in lines]
            f.write(f"=== #{idx} (hint={item.get('character_hint')}, caps={caps}) ===\n")
            f.write(ja + "\n")

    print(f"Dumped 2701-3000 to {out_path}")

if __name__ == "__main__":
    main()
