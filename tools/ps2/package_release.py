"""Package the distributable PS2 v1.0 release archive and SHA-256 manifest."""

from __future__ import annotations

import hashlib
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIST_DIR = ROOT / "dist"
PATCH_PATH = DIST_DIR / "chobits-ps2-zh-hans-v1.0.xdelta"
EXE_PATH = ROOT / "local" / "dist" / "Chobits-PS2-Patcher.exe"
PATCHER_PY = ROOT / "patcher" / "patcher.py"
USAGE_TXT = DIST_DIR / "使用说明.txt"
ZIP_PATH = DIST_DIR / "chobits-ps2-zh-hans-v1.0.zip"
SHA_PATH = DIST_DIR / "SHA256SUMS"

SOURCE_ISO_SHA256 = "de49178e857ad18bc285a836d937c2a6c860daef6249f2dd607554cd70438545"
TARGET_ISO_SHA256 = "07c9eec7a9d75784247e046ed2312aa474ec0e00d9f61f9310bb6e40f4536c3f"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(4 * 1024 * 1024):
            h.update(chunk)
    return h.hexdigest()


def build_usage_text() -> str:
    return (
        "============================================================\n"
        "  《Chobits ～只属于唧的人～》PS2 版 (SLPM-65255)\n"
        "  简体中文完全汉化补丁 v1.0 —— 使用说明\n"
        "============================================================\n\n"
        "一、补丁范围与定位\n"
        "- 版本定位：v1.0 PS2 纯文本完全汉化正式版。\n"
        "- 收录内容：主可执行文件 SLPM_652.55 内全部 13,012 条剧情对话、房间交互、\n"
        "  系统菜单、人名铭牌、周日程/老虎机奖励提示、记忆卡空间提示与自建简体中文字库。\n"
        "- 边界说明：本版本仅包含文本与字库汉化，未重压过场视频字幕或内嵌标题等贴图（TIM2）。\n\n"
        "二、兼容的原版镜像（二选一，工具会自动识别）\n"
        "1. 标准 ISO 9660 镜像：2,204,073,984 字节\n"
        "2. 含 NER5 尾标镜像（Nero NRG 或网传常见 .iso）：2,204,074,140 字节\n"
        "   （打补丁器会自动剥离末尾 156 字节 NER5 尾标并校验前 2,204,073,984 字节）\n"
        f"   原盘有效音轨 SHA-256：{SOURCE_ISO_SHA256}\n"
        f"   汉化成品 ISO SHA-256：{TARGET_ISO_SHA256}\n\n"
        "三、Windows 图形化一键打补丁（推荐）\n"
        "1. 解压本压缩包到任意不含特殊只读权限的文件夹（保持 .exe 与 .xdelta 在同一目录）。\n"
        "2. 双击运行 Chobits-PS2-Patcher.exe。\n"
        "3. 选择你的日版原盘镜像（.iso / .nrg），工具已自动定位同目录补丁与默认输出路径。\n"
        "4. 点击「开始校验并生成汉化 ISO」，等待原盘校验与写入完成即可。\n\n"
        "四、跨平台 / 命令行方式（macOS / Linux / Windows Python 3.10+）\n"
        "1. 使用内置纯 Python 脚本（无需额外第三方依赖）：\n"
        "   python3 patcher.py <原盘镜像路径> -o Chobits-PS2-SLPM65255-zh-hans-v1.0.iso\n"
        "2. 或使用通用 xdelta3 工具（仅限 2,204,073,984 B 标准 ISO 原盘）：\n"
        "   xdelta3 -d -s <SLPM-65255-JP.iso> chobits-ps2-zh-hans-v1.0.xdelta <输出.iso>\n\n"
        "五、模拟器与实机运行提示\n"
        "- 推荐模拟器：PCSX2 2.x（使用原盘区域 NTSC-J，无需额外补丁或特殊设置）。\n"
        "- 游戏存档兼容性：可继承日版 PS2 记忆卡正式游戏存档；\n"
        "  若使用了其他版本的 PCSX2 即时存档（.p2s），因 ELF 校验码变更为 6407E798，\n"
        "  请勿跨版本混用旧即时存档，改用记忆卡正式读档即可。\n"
    )


def main() -> int:
    for required in (PATCH_PATH, EXE_PATH, PATCHER_PY):
        if not required.is_file():
            raise FileNotFoundError(f"Missing release input: {required}")

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    USAGE_TXT.write_text(build_usage_text(), encoding="utf-8")

    stage_root = ROOT / ".tmp" / "release_stage" / "chobits-ps2-zh-hans-v1.0"
    if stage_root.parent.exists():
        shutil.rmtree(stage_root.parent)
    stage_root.mkdir(parents=True, exist_ok=True)

    payload_files = [
        (PATCH_PATH, PATCH_PATH.name),
        (EXE_PATH, EXE_PATH.name),
        (PATCHER_PY, PATCHER_PY.name),
        (USAGE_TXT, USAGE_TXT.name),
    ]
    for src, dst_name in payload_files:
        shutil.copy2(src, stage_root / dst_name)

    inner_sha_lines = [f"{sha256_file(stage_root / name)} *{name}" for _, name in payload_files]
    inner_sha_lines.extend(
        [
            f"# Reference Source ISO Track (2,204,073,984 B): {SOURCE_ISO_SHA256}",
            f"# Reference Patched ISO (SLPM-65255-zh-hans v1.0, 2,204,073,984 B): {TARGET_ISO_SHA256}",
        ]
    )
    (stage_root / "SHA256SUMS").write_text("\n".join(inner_sha_lines) + "\n", encoding="utf-8")

    tmp_zip = ZIP_PATH.with_name(ZIP_PATH.name + ".tmp")
    if tmp_zip.exists():
        tmp_zip.unlink()
    with zipfile.ZipFile(tmp_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for item in sorted(stage_root.iterdir()):
            zf.write(item, arcname=f"chobits-ps2-zh-hans-v1.0/{item.name}")
    tmp_zip.replace(ZIP_PATH)

    dist_sha_lines = [
        f"{sha256_file(PATCH_PATH)} *{PATCH_PATH.name}",
        f"{sha256_file(ZIP_PATH)} *{ZIP_PATH.name}",
        f"{sha256_file(USAGE_TXT)} *{USAGE_TXT.name}",
        f"# Reference Source ISO Track (2,204,073,984 B): {SOURCE_ISO_SHA256}",
        f"# Reference Patched ISO (SLPM-65255-zh-hans v1.0, 2,204,073,984 B): {TARGET_ISO_SHA256}",
    ]
    SHA_PATH.write_text("\n".join(dist_sha_lines) + "\n", encoding="utf-8")
    shutil.rmtree(stage_root.parent)

    print(f"Packaged: {ZIP_PATH} ({ZIP_PATH.stat().st_size:,} bytes)")
    print(f"SHA256SUMS updated at: {SHA_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
