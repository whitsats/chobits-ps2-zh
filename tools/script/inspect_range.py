import json
import sys

def inspect(start, count=20):
    with open('local/script/translation-inventory.jsonl', encoding='utf-8') as f:
        inv = [json.loads(line) for line in f]
    for idx in range(start, min(start + count, len(inv))):
        it = inv[idx]
        lines = (it.get('ja') or '').split('\n')
        caps = []
        for l in lines:
            try:
                b = l.encode('shift_jis')
            except:
                b = l.encode('cp932', errors='replace')
            caps.append(len(b) // 2)
        print(f"#{idx} ({it.get('id')}): {it.get('ja')!r}")
        print(f"    caps={caps}, en={it.get('en')!r}")

if __name__ == '__main__':
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 5801
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    inspect(start, count)
