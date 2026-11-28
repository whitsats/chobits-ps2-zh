import json
from pathlib import Path

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

def inspect_scene(title, start_idx, count):
    print(f"\n==================================================")
    print(f"SCENE: {title} (#{start_idx} - #{start_idx + count - 1})")
    print("==================================================")
    for i in range(start_idx, min(start_idx + count, len(lines))):
        item = lines[i]
        char = item.get("character") or "旁白/系统"
        ja = item["ja"].replace("\n", " ")
        zh = item["pc_zh"].replace("\n", " ")
        print(f"#{i} [{char}]")
        print(f"  日文: {ja}")
        print(f"  中文: {zh}")

if __name__ == "__main__":
    inspect_scene("国分寺稔初会（自制机体与Chobits传闻）", 620, 8)
    inspect_scene("买内衣事件（秀树的害羞与混乱）", 2150, 8)
    inspect_scene("居酒屋打工（大村裕美与秀树）", 1000, 8)
    inspect_scene("清水多香子辅导（复读生与老师）", 2775, 8)
    inspect_scene("喜乐乐蛋糕店（植田店长与电脑由美）", 5002, 8)
    inspect_scene("最终相守篇（结局与真爱誓言）", 12585, 8)
