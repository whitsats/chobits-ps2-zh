import json

with open('data/translation.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        r = json.loads(line)
        text = r.get('ps2_short') or r.get('zh_hans') or ''
        if ' ' in text:
            print(f"Found space in #{r['upstream_id']}: {repr(text)}")
