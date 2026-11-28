# 更新日志 (`CHANGELOG`)

## v1.0 (2026-11-28) — PS2 文本完全汉化正式收口版

### 文本与翻译修复
- **补全 13,012 条 ELF 文本全覆盖**：补入原清单遗漏的 7 连消除奖励槽位 `SLPM_652.55:001e6c40-001e6c7f`（`哇啊！简直难以置信！\n７连消除奖励　３０００元！`），总覆盖率 **13,012 / 13,012**。
- **修复 4 连消除开头残留假名**：修正 `001e6ba0-001e6bcf` 起始偏移，消除游戏中原先出现的「`グ很棒！`」，实机正常显示「`太棒了！\n４连消除奖励　１００元！`」。
- **清零 PS2 ELF 假名残留**：清理 `data/translation.jsonl`（同步至 `data/translation_pc.jsonl` 的 `ps2_zh`）中剩余促音 `っ`、长音 `ー`、中点 `・`、单位 `円` 及标点异常（如 `保存完毕。、`），并通过 `--verify-complete` 严格校验（全盘对话与 UI 无非法假名/越界 ASCII）。
- **术语最终统一**：对齐权威术语表（丝茉茉、齐玛、狄塔、喜乐乐、乐意之至、查比 等）。

### 底层注入与引擎边界修复
- **修复人物铭牌 `NUL` 截断**：`tools/ps2/build.py` 为 8 个邻接人名铭牌槽位（含「店长」「齐玛」等）改用 `\x00` 补尾替代全角空格 `0x8140`，防止 C 字符串读取越界串名。
- **保留记忆卡剩余空间数字占位符 `xxx`**：针对 `memcard_free_string_init` 运行期替换的 ASCII `xxx`（`001dfbdb-001dfc63`），构建器保留原样并避免偶数填充错位或占字模。
- **确定性可重现构建**：两次冷启动构建结果逐字节一致（`SLPM-65255-zh-final.iso`，`2,204,073,984` B，SHA-256 `07c9eec7a9d75784247e046ed2312aa474ec0e00d9f61f9310bb6e40f4536c3f`，PCSX2 CRC `6407E798`）。

### 补丁与分发体系
- 新增纯 Python RFC 3284 VCDIFF 编码/解码器 [`tools/ps2/xdelta.py`](../tools/ps2/xdelta.py)，生成 684,179 B 标准 `.xdelta` 补丁。
- 新增独立图形+命令行补丁器 [`patcher/patcher.py`](../patcher/patcher.py) 及 PyInstaller 单文件构建 [`Chobits-PS2-Patcher.exe`](../patcher/README.md)，自动识别标准 ISO (`2,204,073,984` B) 与 Nero `NER5` 镜像 (`2,204,074,140` B)，并在输入/输出两侧执行严格 SHA-256 校验。
- 新增发行打包脚本 [`tools/ps2/package_release.py`](../tools/ps2/package_release.py) 与完整发布包 `dist/chobits-ps2-zh-hans-v1.0.zip`。

### 已知边界（按约定范围刻意保留）
- 仅做文本与字库汉化，不替换原版 TIM2 内嵌图片文字（如标题菜单英文字样、Weekly Schedule 卡片日文图标、日记本按钮贴图），也不重压片头/过场视频字幕。
- 记忆卡 BIOS 档案标题 `0x1e5c40` 保留日文原串，确保在日版 BIOS / 实机记忆卡管理器下的字符集安全。
