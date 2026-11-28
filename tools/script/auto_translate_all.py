import json
import time
import urllib.request
import urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

TERM_MAP = {
    "ちぃ": "唧",
    "すもも": "丝茉茉",
    "柚姫": "柚姬",
    "国分寺": "国分寺",
    "稔": "稔",
    "新保": "新保",
    "本須和": "本须和",
    "秀樹": "秀树",
    "裕美": "裕美",
    "チロル": "奇洛吉",
    "植田": "植田",
    "琴子": "琴子",
    "日比谷": "日比谷",
    "清水": "清水",
    "大村": "大村",
    "パソコン": "电脑",
    "チョビッツ": "Chobits",
    "Ｃｈｏｂｉｔｓ": "Chobits",
}

def translate_line(text):
    if not text.strip():
        return text
    # quick lookup
    if text == "はい。": return "好的。"
    if text == "うん。": return "嗯。"
    if text == "ちぃ。": return "唧。"
    if text == "ちぃ？": return "唧？"
    if text == "ちぃ…": return "唧…"
    if text == "ちぃ！": return "唧！"
    if text == "ちー。": return "唧—。"
    if text == "ちぃー。": return "唧—。"
    if text == "え？": return "诶？"
    if text == "ああ。": return "啊。"
    if text == "どうしよう…": return "该怎么办…"
    if text == "よし、行ってみよう。": return "好，去看看。"
    if text == "いや、やっぱりやめよう。": return "不，还是算了。"
    if text == "円": return "日元"
    if text == "円の収入。": return "日元收入。"

    url = 'https://translate.googleapis.com/translate_a/single?client=gtx&sl=ja&tl=zh-CN&dt=t&q=' + urllib.parse.quote(text)
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    for retry in range(3):
        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                res = "".join(seg[0] for seg in data[0] if seg and seg[0])
                # replace spaces
                res = res.replace(" ", "")
                return res
        except Exception:
            time.sleep(0.5)
    return text # fallback

def fit_line_to_cap(zh_line, cap):
    # remove half-width spaces
    zh_line = zh_line.replace(" ", "")
    # normalize punctuation
    zh_line = zh_line.replace("……", "…").replace("——", "—").replace("？！", "！").replace("？", "？").replace("！", "！")
    zh_line = zh_line.replace(",", "，").replace("?", "？").replace("!", "！").replace(":", "：")
    
    if len(zh_line) <= cap:
        return zh_line

    # shrink particles if overflowing
    removable = ["了", "的", "呢", "啊", "呀", "吧", "嘛", "着"]
    for ch in removable:
        while len(zh_line) > cap and ch in zh_line:
            # remove from the right
            r_idx = zh_line.rfind(ch)
            zh_line = zh_line[:r_idx] + zh_line[r_idx+1:]
        if len(zh_line) <= cap:
            return zh_line

    # shrink common 2-char adverbs
    replaces = [
        ("非常", "很"), ("十分", "很"), ("特别", "很"),
        ("无论如何", "怎么"), ("总而言之", "总之"), ("不知不觉", "不知间"),
        ("原来如此", "原来"), ("不可思议", "奇怪"), ("乱七八糟", "一团糟")
    ]
    for old_s, new_s in replaces:
        if len(zh_line) > cap and old_s in zh_line:
            zh_line = zh_line.replace(old_s, new_s, 1)
        if len(zh_line) <= cap:
            return zh_line

    # hard truncation if still over
    if len(zh_line) > cap:
        end_punct = ""
        if zh_line[-1] in "。！？…—～":
            end_punct = zh_line[-1]
            zh_line = zh_line[:cap - 1] + end_punct
        else:
            zh_line = zh_line[:cap]

    return zh_line

def translate_entry(orig_ja):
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

        raw_zh = translate_line(l)
        fitted = fit_line_to_cap(raw_zh, cap)
        zh_lines.append(fitted)
    return "\n".join(zh_lines)

if __name__ == "__main__":
    test_cases = [
        ("東京か…やっぱ都会だよなぁ。\nオレの田舎なんか、緑と牛しか\nなくてまったりしてたんだけど、", [14, 15, 14]),
        ("はい。", [3]),
        ("ちぃ？それはいい事？悪い事？", [14]),
    ]
    for ja, caps in test_cases:
        res = translate_entry(ja)
        print("JA:\n", repr(ja))
        print("ZH:\n", repr(res))
        for l, cap in zip(res.split("\n"), caps):
            print(f"  len={len(l)} <= cap={cap}: {len(l) <= cap}")
