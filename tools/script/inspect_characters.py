import json
from collections import defaultdict

with open('local/script/translation-inventory.jsonl', encoding='utf-8') as f:
    inv = [json.loads(l) for l in f]
with open('local/upstream/sam8457-bbb336f/tran_script.json', encoding='utf-8') as f:
    up = json.load(f)

remaining = inv[1201:]
chars = defaultdict(int)
lengths = defaultdict(int)
lines_count = defaultdict(int)

for r in remaining:
    ch = r.get('character_hint') or 'None'
    chars[ch] += 1
    ja = r.get('ja') or ''
    lines = ja.split('\n')
    lines_count[len(lines)] += 1

print(f"Remaining total: {len(remaining)}")
print("Character distribution:")
for ch, cnt in sorted(chars.items(), key=lambda x: -x[1])[:15]:
    print(f"  {ch}: {cnt}")

print("\nLines distribution:")
for lc, cnt in sorted(lines_count.items()):
    print(f"  {lc} lines: {cnt}")
