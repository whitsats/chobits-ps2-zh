import json
import sys

def inspect(start=201, end=250):
    with open('local/script/translation-inventory.jsonl', encoding='utf-8') as f:
        inv = [json.loads(line) for line in f]

    with open('local/upstream/sam8457-bbb336f/tran_script.json', encoding='utf-8') as f:
        up = json.load(f)

    for i in range(start, min(end, len(inv))):
        r = inv[i]
        uid = r['upstream_id']
        u = up.get(uid, {})
        ja = r.get('ja') or ''
        caps = [len(line.encode('shift_jis')) // 2 for line in ja.split('\n')] if ja else []
        en = u.get('tran') or ''
        print(f"#{i} [{r.get('character_hint')}] caps={caps}")
        print(f"  JA: {repr(ja)}")
        print(f"  EN: {repr(en)}")

if __name__ == '__main__':
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 201
    end = int(sys.argv[2]) if len(sys.argv) > 2 else 250
    inspect(start, end)
