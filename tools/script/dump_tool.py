import json

inv_path = 'local/script/translation-inventory.jsonl'
with open(inv_path, 'r', encoding='utf-8') as f:
    items = [json.loads(line) for line in f]

with open('tools/script/dump_11501_12000.txt', 'w', encoding='utf-8') as out:
    for i in range(11501, min(12001, len(items))):
        item = items[i]
        orig_ja = item.get('ja', '')
        lines = orig_ja.split('\n')
        caps = []
        for l in lines:
            try:
                b = l.encode('shift_jis')
            except UnicodeEncodeError:
                b = l.encode('cp932', errors='replace')
            caps.append(len(b) // 2)
        out.write(f"{i}: {repr(orig_ja)} -> caps={caps}\n")
print(f"Dumped 11501 ~ {min(12000, len(items)-1)}")
