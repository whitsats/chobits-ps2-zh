import json

with open('local/script/translation-inventory.jsonl', encoding='utf-8') as f:
    inv = [json.loads(l) for l in f]
with open('local/upstream/sam8457-bbb336f/tran_script.json', encoding='utf-8') as f:
    up = json.load(f)

for i in range(1201, 1350):
    r = inv[i]
    u = up.get(r['upstream_id'], {})
    ja = r.get('ja') or ''
    caps = [len(line.encode('shift_jis')) // 2 for line in ja.split('\n')]
    ch = r.get('character_hint') or 'None'
    en = u.get('tran') or ''
    # print in compact format
    print(f"#{i} [{ch}] caps={caps} ja={repr(ja)} en={repr(en)}")
