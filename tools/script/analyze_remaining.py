import json
from collections import Counter

with open('local/script/translation-inventory.jsonl', encoding='utf-8') as f:
    inv = [json.loads(l) for l in f]

remaining = inv[1201:]
ja_texts = [r.get('ja') or '' for r in remaining]
counter = Counter(ja_texts)

print(f"Total remaining records: {len(remaining)}")
print(f"Unique JA strings: {len(counter)}")
print("Top 20 most frequent texts:")
for text, count in counter.most_common(20):
    print(f"  [{count} times] {repr(text)}")
