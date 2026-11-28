"""
Character Inference Engine:
Resolves missing characters from dialogue continuity, pronouns, and speech patterns.
"""

import json
from pathlib import Path

def resolve_all_characters(pc_file="data/translation_pc.jsonl"):
    path = Path(pc_file)
    lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

    resolved_count = 0
    prev_char = None
    prev_ja = ""

    for i, item in enumerate(lines):
        char = item.get("character")
        ja = item.get("ja", "").strip()

        # If already set, update prev and continue
        if char:
            prev_char = char
            prev_ja = ja
            continue

        inferred = None

        # 1. Obvious speech indicators
        if "ちぃ" in ja and len(ja) <= 10:
            inferred = "唧"
        elif "すもも" in ja and ("ですー" in ja or "ハァイー" in ja or "らじゃー" in ja):
            inferred = "丝茉茉"
        elif ja.startswith("（") and ja.endswith("）"):
            # Parenthetical hint or internal thought
            if "ボタン" in ja or "セーブ" in ja or "ロード" in ja or "メニュー" in ja:
                inferred = "系统提示"
            else:
                inferred = prev_char if prev_char else "本须和秀树"

        # 2. Sentence continuity: continuation of previous speaker's utterance
        elif prev_char and prev_char not in ["系统提示", "选项"]:
            # If previous ended without terminal punctuation, or current starts with connector
            if prev_ja and not prev_ja.endswith(("。", "！", "？", "!", "?", "」", "）", "…")):
                inferred = prev_char
            elif ja.startswith(("けど", "から", "のに", "ので", "って", "と、", "て、", "で、", "じゃなく", "だし", "んだし")):
                inferred = prev_char
            elif ja.startswith(("…", "——", "――")):
                inferred = prev_char

        # 3. Pronoun detection if still unknown
        if not inferred:
            if "オレ" in ja or "おれ" in ja:
                # Default to Hideki unless Shinbo context
                inferred = "本须和秀树"
            elif "アタシ" in ja:
                inferred = "大村裕美"

        if inferred:
            item["character"] = inferred
            resolved_count += 1
            prev_char = inferred
        else:
            prev_char = None

        prev_ja = ja

    with open(path, "w", encoding="utf-8") as f:
        for item in lines:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(f"Character inference complete. Inferred {resolved_count} missing character assignments.")

if __name__ == "__main__":
    resolve_all_characters()
