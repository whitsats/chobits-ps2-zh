import json

with open('local/script/translation-inventory.jsonl', encoding='utf-8') as f:
    inv = [json.loads(l) for l in f]
with open('local/upstream/sam8457-bbb336f/tran_script.json', encoding='utf-8') as f:
    up = json.load(f)

for i in range(1201, 1225):
    r = inv[i]
    u = up.get(r['upstream_id'], {})
    print(f"#{i} [{r.get('character_hint')}]:")
    print(f"  JA: {repr(r.get('ja'))}")
    print(f"  EN: {repr(u.get('tran'))}")
