# Chobits PS2 (`SLPM-65255`) 简体中文汉化补丁 v1.0

面向 PlayStation 2 版《ちょびっツ ～ちぃだけのヒト～》（日版 `SLPM-65255`）的 **v1.0 纯文本完全汉化正式版**发布包。

## 发布内容与边界说明

- **版本范围**：主程序 `SLPM_652.55` 内全部 **13,012** 条剧本对话、人名铭牌、系统菜单、房间互动、周计划/老虎机奖励文本、记忆卡空间提示与自建简体中文字库（替换 1,257 个字模）。
- **明确不改动项**：保留原版标题/按钮/CG 内嵌 TIM2 贴图与片头过场视频（未注入中文字幕及重压视频），记忆卡 BIOS 存档名保持日版原样以保障原盘兼容性。
- **独立边界**：仅针对 PS2 原版镜像；未包含或修改同仓库下的 GBA / WebGAL / Android 分支工程。

## 发布包结构 (`dist/`)

| 文件 | 大小 | 说明 |
| --- | --- | --- |
| `chobits-ps2-zh-hans-v1.0.zip` | 13,519,818 B | 玩家分发压缩包（内含 `.xdelta` 补丁、Windows 图形补丁器 `Chobits-PS2-Patcher.exe`、纯 Python 跨平台脚本 `patcher.py`、`使用说明.txt` 与 `SHA256SUMS`） |
| `chobits-ps2-zh-hans-v1.0.xdelta` | 684,179 B | 标准 RFC 3284 VCDIFF 差分补丁（仅修改 ELF 所在首个 8 MiB 窗口，兼容通用 `xdelta3` / Delta Patcher） |
| `使用说明.txt` | 2,402 B | 面向玩家的使用指引、兼容性说明与运行注意事项 |
| `SHA256SUMS` | — | 发布文件及输入/输出 ISO 校验清单 |

## 校验指纹（SHA-256）

- **标准日版 ISO Track (`2,204,073,984` B)**：`de49178e857ad18bc285a836d937c2a6c860daef6249f2dd607554cd70438545`
- **含 `NER5` 尾标镜像 (`2,204,074,140` B)**：`Chobits-PS2-Patcher.exe` 与 `patcher.py` 会自动验证末尾 156 字节 `NER5` 尾标并对齐前 `2,204,073,984` 字节音轨
- **v1.0 简体中文成品 ISO (`2,204,073,984` B)**：`07c9eec7a9d75784247e046ed2312aa474ec0e00d9f61f9310bb6e40f4536c3f`（PCSX2 游戏校验码 CRC：`6407E798`）

## 快速打补丁

1. **Windows 玩家**：解压 `chobits-ps2-zh-hans-v1.0.zip`，双击 `Chobits-PS2-Patcher.exe`，选择日版原盘镜像即可自动校验并生成汉化 ISO。
2. **命令行 / 跨平台**：
   ```bash
   python3 patcher.py "<日版原盘.iso>" --out "Chobits-PS2-SLPM65255-zh-hans-v1.0.iso"
   ```
   或使用通用 `xdelta3`（需标准 `2,204,073,984` B ISO）：
   ```bash
   xdelta3 -d -s SLPM-65255-JP.iso chobits-ps2-zh-hans-v1.0.xdelta SLPM-65255-zh-hans-v1.0.iso
   ```
