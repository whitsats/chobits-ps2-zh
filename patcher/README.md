# Chobits PS2 汉化补丁安装器 (`patcher`)

面向《Chobits ～ちぃだけのヒト～》（日版 PS2 `SLPM-65255`）v1.0 简体中文文本汉化版的独立补丁应用工具，基于标准 RFC 3284 VCDIFF (`.xdelta`) 差分格式，无需外部第三方 `xdelta3` 程序即可运行并打包为单文件 Windows 可执行程序。

## 兼容的源镜像格式

1. **标准 ISO 9660 镜像**：`2,204,073,984` 字节
2. **含 `NER5` 尾标镜像（如 Nero NRG 或网传常见转制 `.iso`）**：`2,204,074,140` 字节（自动识别末尾 156 字节 `NER5` 尾标并剥离后生成标准 `2,204,073,984` B 汉化 ISO）

两者的前 `2,204,073,984` 字节均需匹配日版原盘 SHA-256：
`de49178e857ad18bc285a836d937c2a6c860daef6249f2dd607554cd70438545`

输出 v1.0 简体中文版 ISO SHA-256：
`07c9eec7a9d75784247e046ed2312aa474ec0e00d9f61f9310bb6e40f4536c3f`

## 用法

```powershell
# 图形界面（直接双击 Chobits-PS2-Patcher.exe 即可）
python -B patcher/patcher.py

# 命令行直接生成汉化 ISO
python -B patcher/patcher.py "<原盘.iso>" --out "Chobits-zh-hans-v1.0.iso"

# 仅校验手头镜像是否为支持的原盘
python -B patcher/patcher.py "<原盘.iso>" --verify-only
```

## 打包单文件 `.exe`

```powershell
python -m PyInstaller --noconfirm --distpath local/dist --workpath local/pyi patcher/patcher.spec
```
