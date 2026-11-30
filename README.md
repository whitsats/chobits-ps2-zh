# Chobits ～只属于唧的人～ PS2 简体中文汉化 v1.0

PlayStation 2 版《ちょびっツ ～ちぃだけのヒト～》（日版 `SLPM-65255`）的简体中文文本汉化工程：译文、构建器、差分补丁与补丁器。

[项目主页](https://whitsats.github.io/chobits-ps2-zh/) · [最新发布](https://github.com/whitsats/chobits-ps2-zh/releases/latest) · [PS2 → WebGAL / Android 移植](https://github.com/whitsats/chobits-ps2-port)（[图文页](https://whitsats.github.io/chobits-ps2-port/)） · [GBA 同作汉化](https://github.com/whitsats/chobits-gba-zh)（[图文页](https://whitsats.github.io/chobits-gba-zh/)）

本仓库只包含 **PS2 汉化**工程。同一份译文衍生的 WebGAL / Android 移植已拆分至独立仓库 [whitsats/chobits-ps2-port](https://github.com/whitsats/chobits-ps2-port)（[项目页](https://whitsats.github.io/chobits-ps2-port/)），其代码、素材与站点不放在本仓库；因此 `docs/HANDOFF.md`（汉化期间的逆向交接记录）里指向移植文档的链接（如 `webgal-port.md`）请在移植仓库查看。

本仓库不提供日版 ISO、从盘内提取的素材、存档或成品 ISO。打补丁需要自己合法持有的日版原盘。

| 想了解什么 | 从哪里开始 |
| --- | --- |
| 汉化范围、发布包结构与校验值 | [dist/README.md](dist/README.md) |
| 怎么打补丁（玩家向） | [dist/使用说明.txt](dist/使用说明.txt)、[patcher/README.md](patcher/README.md) |
| 汉化怎么做：文本定位、字库、注入 | [docs/HANDOFF.md](docs/HANDOFF.md) |
| 系统与玩法结构（周计划、奖励、菜单） | [docs/systems-map.md](docs/systems-map.md)、[docs/weekly-system.md](docs/weekly-system.md) |
| 立项时的取证与实施计划 | [docs/plans/2026-11-20-chobits-localization-port.md](docs/plans/2026-11-20-chobits-localization-port.md) |
| 构建与差分发布 | [tools/ps2/build.py](tools/ps2/build.py)、[tools/ps2/xdelta.py](tools/ps2/xdelta.py)、[tools/ps2/package_release.py](tools/ps2/package_release.py) |
| v1.0 的验收记录 | [docs/quality/verification-v1.0.json](docs/quality/verification-v1.0.json)、[dist/CHANGELOG.md](dist/CHANGELOG.md) |

## v1.0 覆盖了什么

v1.0 是**纯文本完全汉化**正式版，只改 ELF 里的文本与自建字库：

- 主程序 `SLPM_652.55` 内 **13,012 条**文本：剧本对话、人名铭牌、系统菜单、房间互动、周计划与老虎机奖励、记忆卡空间提示；含此前清单遗漏的 7 连消除奖励槽位。
- 替换 **1,257 个字模**，用简体字体光栅化后写入原字库可复用的双字节码位。
- 修掉 8 个相邻人名铭牌的 `NUL` 截断问题（改用 `\x00` 补尾），保留记忆卡剩余空间的 ASCII `xxx` 占位符。
- ELF 实际变更 513,687 字节；两次冷启动构建逐字节一致。
- 发布为 684,179 字节的标准 `.xdelta`（RFC 3284 VCDIFF），只用通用 `xdelta3` 也能打。

刻意不做的部分：原版 TIM2 内嵌贴图（标题字体、周计划卡片图标、日记本按钮等）与片头/过场视频字幕保持日版原样；记忆卡 BIOS 档案名保留日文串，保证在日版 BIOS 下读写正常。

## 打补丁

```bash
# 图形化（Windows，解压发布包后双击）
Chobits-PS2-Patcher.exe

# 命令行，本地不需要 xdelta3
python3 patcher.py "SLPM-65255-JP.iso" --out "Chobits-zh-hans-v1.0.iso"

# 通用 xdelta3（仅限标准 2,204,073,984 B ISO）
xdelta3 -d -s SLPM-65255-JP.iso chobits-ps2-zh-hans-v1.0.xdelta out.iso
```

补丁器自动识别标准 ISO 与带 156 字节 `NER5` 尾标的镜像，并在输入、输出两侧各校验一次 SHA-256。

| 项 | SHA-256 |
| --- | --- |
| 日版原盘数据轨 `2,204,073,984 B` | `de49178e857ad18bc285a836d937c2a6c860daef6249f2dd607554cd70438545` |
| v1.0 成品 ISO `2,204,073,984 B`（PCSX2 CRC `6407E798`） | `07c9eec7a9d75784247e046ed2312aa474ec0e00d9f61f9310bb6e40f4536c3f` |

## 仓库结构

```
data/      glossary.tsv 与日中对照译文（translation.jsonl、translation_pc.jsonl）
dist/      v1.0 发布包：xdelta、zip、使用说明、校验清单、更新日志
docs/      汉化逆向交接记录、系统结构、周计划结构、立项取证、验收 JSON
patcher/   独立补丁器（图形 + 命令行）与 PyInstaller 打包配置
tools/     script/ 文本抽取与译文维护、disc/ 盘体读取、ps2/ 构建、字库、校验、差分与打包
site/      项目主页（GitHub Pages）
```

重建成品需要日版原盘、从盘内抽取的清单与字体，这些都不入库；构建入口与参数见 `tools/ps2/build.py`。

## 免责

仅供学习交流。请使用自己合法拥有的日版原盘打补丁，支持正版。日文原版文本、字模、贴图与影片的版权归原著作权人所有，本项目只做汉化替换。
