import json

with open('local/script/translation-inventory.jsonl', encoding='utf-8') as f:
    inv = [json.loads(l) for l in f]
with open('local/upstream/sam8457-bbb336f/tran_script.json', encoding='utf-8') as f:
    up = json.load(f)

for i in range(1201, len(inv)):
    r = inv[i]
    en = up.get(r['upstream_id'], {}).get('tran')
    if not en:
        print(f"#{i}: ja={repr(r.get('ja'))}")
