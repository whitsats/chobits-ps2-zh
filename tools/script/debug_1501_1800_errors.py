import json
import importlib
import tools.script.translate_batch_1501_1800 as mod

with open('local/script/translation-inventory.jsonl', encoding='utf-8') as f:
    inv = [json.loads(l) for l in f]

for idx, (zh_hans, ps2_short) in sorted(mod.TRANSLATIONS.items()):
    item = inv[idx]
    orig_ja = item.get("ja") or ""
    old_lines = orig_ja.split("\n")
    chinese = ps2_short or zh_hans
    new_lines = chinese.split("\n")
    caps = [len(l.encode("shift_jis")) // 2 for l in old_lines]

    has_err = False
    if len(old_lines) != len(new_lines):
        has_err = True
    else:
        for l_idx, (cap, new_l) in enumerate(zip(caps, new_lines), 1):
            if len(new_l) > cap:
                has_err = True

    if has_err:
        print(f"#{idx} [caps={caps}]:")
        for i, l in enumerate(old_lines):
            print(f"  orig line {i+1} (cap={caps[i]}): {repr(l)}")
        for i, l in enumerate(new_lines):
            print(f"  trans line {i+1} (len={len(l)}): {repr(l)}")
