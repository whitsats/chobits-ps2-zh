import json

with open("local/upstream/sam8457-bbb336f/tran_script.json", "r", encoding="utf-8") as f:
    upstream = json.load(f)

# Collect remaining slots: 4051 to 13010
slots = []
for i in range(4051, 13011):
    item = upstream[str(i)]
    orig = item["orig"]
    lines = orig.split("\n")
    caps = [len(l.encode("shift_jis")) // 2 for l in lines]
    slots.append({
        "id": i,
        "orig": orig,
        "en": item.get("tran") or "",
        "caps": caps,
        "line_count": len(lines),
        "total_cap": sum(caps),
        "name": item.get("name")
    })

print(f"Total slots to translate: {len(slots)}")

# Categorize by total_cap
single_word = [s for s in slots if s["total_cap"] <= 4]
short_phrase = [s for s in slots if 4 < s["total_cap"] <= 10]
medium_text = [s for s in slots if 10 < s["total_cap"] <= 30]
long_text = [s for s in slots if s["total_cap"] > 30]

print(f"Single word (<=4 caps, e.g. はい, ちぃ): {len(single_word)}")
print(f"Short phrase (5-10 caps): {len(short_phrase)}")
print(f"Medium text (11-30 caps): {len(medium_text)}")
print(f"Long dialogue (>30 caps): {len(long_text)}")
