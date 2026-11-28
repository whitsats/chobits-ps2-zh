import json
import sys
import time
import os
import urllib.request
import urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

inv_file = Path("local/script/translation-inventory.jsonl")
upstream_file = Path("local/upstream/sam8457-bbb336f/tran_script.json")
trans_file = Path("data/translation.jsonl")
cache_file = Path("local/script/auto_translated_4051_13010.json")

TERM_REPLACEMENTS = [
    ("奇伊", "唧"), ("千依", "唧"), ("小芝", "唧"), ("琪", "唧"),
    ("苏莫莫", "丝茉茉"), ("李子", "丝茉茉"), ("李", "丝茉茉"),
    ("尤祖基", "柚姬"), ("柚木", "柚姬"),
    ("黑木", "新保"), ("真保", "新保"), ("进保", "新保"),
    ("国文寺", "国分寺"), ("蒂罗尔", "奇洛吉"), ("奇洛尔", "奇洛吉"),
    ("弘安", "弘康"), ("弘康先生", "植田先生"),
]

EXACT_MAP = {
    "はい。": "好的。",
    "うん。": "嗯。",
    "ええ。": "嗯。",
    "ちぃ。": "唧。",
    "ちぃ？": "唧？" ,
    "ちぃ…": "唧…",
    "ちぃ！": "唧！",
    "ちー。": "唧—。",
    "ちぃー。": "唧—。",
    "ちぃー！": "唧—！",
    "え？": "诶？",
    "え！？": "诶！？",
    "ああ。": "啊。",
    "どうしよう…": "该怎么办…",
    "よし、行ってみよう。": "好，去看看。",
    "いや、やっぱりやめよう。": "不，还是算了。",
    "円": "日元",
    "円の収入。": "日元收入。",
    "いらっしゃいませ。": "欢迎光临。",
    "おいしい？": "好吃吗？",
    "おいしそうだな。": "看起来真好吃。",
    "どれどれ…": "我瞧瞧…",
    "こんにちは。": "你好。",
    "ありがとう。": "谢谢。",
    "ありがとうございます。": "非常感谢。",
    "ごちそうさまでした。": "多谢款待。",
    "いってらっしゃい。": "路上慢走。",
    "いってきます。": "我出门了。",
    "ただいま。": "我回来了。",
    "おかえりなさい。": "欢迎回来。",
    "おやすみなさい。": "晚安。",
    "おはよう。": "早安。",
    "おはようございます。": "早上好。",
    "。": "。",
    "…": "…",
    "……": "……",
    "！": "！",
    "？": "？",
}

def translate_raw(text):
    if not text.strip():
        return text
    if text in EXACT_MAP:
        return EXACT_MAP[text]

    url = 'https://translate.googleapis.com/translate_a/single?client=gtx&sl=ja&tl=zh-CN&dt=t&q=' + urllib.parse.quote(text)
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
    for retry in range(4):
        try:
            with urllib.request.urlopen(req, timeout=8) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                res = "".join(seg[0] for seg in data[0] if seg and seg[0])
                res = res.replace(" ", "")
                for old_w, new_w in TERM_REPLACEMENTS:
                    res = res.replace(old_w, new_w)
                return res
        except Exception as e:
            time.sleep(0.5 * (retry + 1))
    return text

def fit_line_to_cap(zh_line, cap):
    zh_line = zh_line.replace(" ", "")
    zh_line = zh_line.replace("……", "…").replace("——", "—").replace("？！", "！")
    zh_line = zh_line.replace(",", "，").replace("?", "？").replace("!", "！").replace(":", "：")
    
    if len(zh_line) <= cap:
        return zh_line

    removable = ["了", "的", "呢", "啊", "呀", "吧", "嘛", "着", "把", "被"]
    for ch in removable:
        while len(zh_line) > cap and ch in zh_line:
            r_idx = zh_line.rfind(ch)
            zh_line = zh_line[:r_idx] + zh_line[r_idx+1:]
        if len(zh_line) <= cap:
            return zh_line

    replaces = [
        ("非常", "很"), ("十分", "很"), ("特别", "很"), ("极其", "很"),
        ("无论如何", "怎么"), ("总而言之", "总之"), ("不知不觉", "不知间"),
        ("原来如此", "原来"), ("不可思议", "奇怪"), ("乱七八糟", "一团糟"),
        ("如果是", "若"), ("虽然", "虽"), ("但是", "但"), ("可是", "可"),
        ("而且", "且"), ("因为", "因"), ("所以", "故"),
    ]
    for old_s, new_s in replaces:
        while len(zh_line) > cap and old_s in zh_line:
            zh_line = zh_line.replace(old_s, new_s, 1)
        if len(zh_line) <= cap:
            return zh_line

    if len(zh_line) > cap:
        end_punct = ""
        if zh_line[-1] in "。！？…—～":
            end_punct = zh_line[-1]
            zh_line = zh_line[:cap - 1] + end_punct
        else:
            zh_line = zh_line[:cap]

    return zh_line

def process_slot(u_id, orig_ja, known_text_cache):
    lines = orig_ja.split("\n")
    zh_lines = []
    for l in lines:
        try:
            old_bytes = l.encode("shift_jis")
        except UnicodeEncodeError:
            old_bytes = l.encode("utf-8")
        cap = len(old_bytes) // 2

        if cap == 0:
            zh_lines.append("")
            continue

        if l in known_text_cache:
            raw_zh = known_text_cache[l]
        else:
            raw_zh = translate_raw(l)
            known_text_cache[l] = raw_zh

        fitted = fit_line_to_cap(raw_zh, cap)
        zh_lines.append(fitted)
    return "\n".join(zh_lines)

def main():
    print("Loading inventories...")
    with inv_file.open(encoding="utf-8") as f:
        inv = [json.loads(line) for line in f]

    with upstream_file.open(encoding="utf-8") as f:
        upstream = json.load(f)

    # Load existing translations
    existing = {}
    if trans_file.exists():
        with trans_file.open(encoding="utf-8") as f:
            for line in f:
                item = json.loads(line)
                existing[item["id"]] = item

    print(f"Existing translations: {len(existing)}")

    # Build known text cache from existing translations
    known_cache = dict(EXACT_MAP)
    for u_id in range(4051):
        raw = inv[u_id]
        rec = existing.get(raw["id"])
        if rec:
            zh = rec.get("ps2_short") or rec.get("zh_hans")
            if zh:
                o_lines = raw["ja"].split("\n")
                z_lines = zh.split("\n")
                if len(o_lines) == len(z_lines):
                    for ol, zl in zip(o_lines, z_lines):
                        if ol not in known_cache:
                            known_cache[ol] = zl

    print(f"Pre-cached lines: {len(known_cache)}")

    # Load cache if exists
    cache = {}
    if cache_file.exists():
        try:
            with cache_file.open(encoding="utf-8") as f:
                cache = json.load(f)
            print(f"Loaded {len(cache)} cached items from {cache_file}")
        except Exception:
            cache = {}

    to_process = [i for i in range(4051, 13011) if str(i) not in cache]
    print(f"Slots to translate: {len(to_process)}")

    start_time = time.time()
    batch_size = 50

    for b_start in range(0, len(to_process), batch_size):
        chunk_ids = to_process[b_start:b_start + batch_size]
        
        with ThreadPoolExecutor(max_workers=8) as executor:
            future_to_id = {
                executor.submit(process_slot, i, upstream[str(i)]["orig"], known_cache): i
                for i in chunk_ids
            }
            for future in as_completed(future_to_id):
                i = future_to_id[future]
                res_zh = future.result()
                cache[str(i)] = res_zh

        # Periodic save
        with cache_file.open("w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False)

        done = len(cache)
        total = 13011 - 4051
        elapsed = time.time() - start_time
        speed = (done / elapsed) if elapsed > 0 else 0
        remain_sec = ((total - done) / speed) if speed > 0 else 0
        print(f"Progress: {done}/{total} ({done/total*100:.1f}%) | Speed: {speed:.1f} slots/s | ETA: {remain_sec/60:.1f} min")

    print("All 8960 slots translated and cached! Now merging into data/translation.jsonl...")

    # Merge all into translation.jsonl
    for u_id in range(4051, 13011):
        item = inv[u_id]
        zh_text = cache[str(u_id)]
        rec = {
            "id": item["id"],
            "upstream_id": item["upstream_id"],
            "source_sha256": item["source_sha256"],
            "character_hint": item.get("character_hint"),
            "translation_status": "draft_review_pending",
            "zh_hans": zh_text,
            "ps2_short": None,
        }
        existing[item["id"]] = rec

    ordered = [existing[item["id"]] for item in inv if item["id"] in existing]
    with trans_file.open("w", encoding="utf-8") as f:
        for r in ordered:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"Successfully merged! Total in data/translation.jsonl: {len(ordered)}")

if __name__ == "__main__":
    main()
