"""Chobits PS2 (SLPM-65255) v1.0 简体中文汉化补丁安装器 (GUI + CLI).

支持两种正版日版镜像格式（自动识别）：
1. 标准 ISO 9660 光盘镜像：2,204,073,984 字节
2. 带 NER5 尾标镜像（如 Nero NRG / 网传常见转制 .iso）：2,204,074,140 字节（末尾含 156 字节 NER5 尾标）
"""

from __future__ import annotations

import argparse
import hashlib
import os
import sys
import threading
from pathlib import Path
from typing import Callable

APP_TITLE = "Chobits PS2 (SLPM-65255) 简体中文汉化补丁 v1.0"
VERSION = "v1.0"

TRACK_SIZE = 2_204_073_984
NRG_SIZE = 2_204_074_140
NRG_TRAILER_SIZE = NRG_SIZE - TRACK_SIZE  # 156 bytes

SOURCE_SHA256 = "de49178e857ad18bc285a836d937c2a6c860daef6249f2dd607554cd70438545"
PATCHED_SHA256 = "07c9eec7a9d75784247e046ed2312aa474ec0e00d9f61f9310bb6e40f4536c3f"

DEFAULT_PATCH_NAME = "chobits-ps2-zh-hans-v1.0.xdelta"
DEFAULT_OUT_NAME = "Chobits-PS2-SLPM65255-zh-hans-v1.0.iso"

VCDIFF_MAGIC = b"\xD6\xC3\xC4\x00"
_OP_NOOP, _OP_ADD, _OP_RUN, _OP_COPY = 0, 1, 2, 3


def _build_default_code_table() -> list[tuple[int, int, int, int, int, int]]:
    """Construct the RFC 3284 Section 5.6 default instruction code table."""
    table: list[tuple[int, int, int, int, int, int]] = [(_OP_RUN, 0, 0, _OP_NOOP, 0, 0)]
    for sz in range(18):
        table.append((_OP_ADD, sz, 0, _OP_NOOP, 0, 0))
    for mode in range(9):
        table.append((_OP_COPY, 0, mode, _OP_NOOP, 0, 0))
        for sz in range(4, 19):
            table.append((_OP_COPY, sz, mode, _OP_NOOP, 0, 0))
    for mode in range(6):
        for add_sz in range(1, 5):
            for copy_sz in range(4, 7):
                table.append((_OP_ADD, add_sz, 0, _OP_COPY, copy_sz, mode))
    for mode in range(6, 9):
        for add_sz in range(1, 5):
            table.append((_OP_ADD, add_sz, 0, _OP_COPY, 4, mode))
    for mode in range(9):
        table.append((_OP_COPY, 4, mode, _OP_ADD, 1, 0))
    assert len(table) == 256
    return table


_DEFAULT_TABLE = _build_default_code_table()


def _read_varint(buf: bytes | memoryview, pos: int) -> tuple[int, int]:
    val = 0
    while True:
        b = buf[pos]
        pos += 1
        val = (val << 7) | (b & 0x7F)
        if (b & 0x80) == 0:
            return val, pos


class _AddressCache:
    """RFC 3284 Section 5.1 Near/Same address decoder."""

    def __init__(self) -> None:
        self.near = [0, 0, 0, 0]
        self.same = [0] * (3 * 256)
        self.next_slot = 0

    def update(self, addr: int) -> None:
        self.near[self.next_slot] = addr
        self.next_slot = (self.next_slot + 1) & 3
        self.same[addr % 768] = addr

    def decode(self, addr_buf: memoryview, apos: int, here: int, mode: int) -> tuple[int, int]:
        if mode == 0:
            addr, apos = _read_varint(addr_buf, apos)
        elif mode == 1:
            off, apos = _read_varint(addr_buf, apos)
            addr = here - off
        elif 2 <= mode <= 5:
            off, apos = _read_varint(addr_buf, apos)
            addr = self.near[mode - 2] + off
        else:
            m = mode - 6
            addr = self.same[m * 256 + addr_buf[apos]]
            apos += 1
        self.update(addr)
        return addr, apos


def _app_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def find_default_patch() -> Path | None:
    app_dir = _app_dir()
    candidates = [
        app_dir / DEFAULT_PATCH_NAME,
        app_dir.parent / "dist" / DEFAULT_PATCH_NAME,
        Path.cwd() / DEFAULT_PATCH_NAME,
        Path.cwd() / "dist" / DEFAULT_PATCH_NAME,
    ]
    for path in candidates:
        if path.is_file():
            return path.resolve()
    return None


def inspect_source(source: Path) -> tuple[str, int]:
    """Validate source image container size / Nero NER5 trailer and return (label, track_size)."""
    if not source.is_file():
        raise FileNotFoundError(f"找不到输入镜像文件：{source}")
    size = source.stat().st_size
    if size == TRACK_SIZE:
        return "标准 ISO 9660 镜像 (2,204,073,984 B)", TRACK_SIZE
    if size == NRG_SIZE:
        with source.open("rb") as fh:
            fh.seek(TRACK_SIZE)
            trailer = fh.read(NRG_TRAILER_SIZE)
        if len(trailer) == NRG_TRAILER_SIZE and trailer[-12:-8] == b"NER5":
            recorded = int.from_bytes(trailer[-8:], "big")
            if recorded == TRACK_SIZE:
                return "Nero NRG 音轨镜像 (2,204,074,140 B，自动剥离末尾 156B NER5 尾标)", TRACK_SIZE
        raise ValueError(
            "输入文件大小为 2,204,074,140 B，但末尾 156 字节不是合法的 NER5 尾标，无法确认原始光盘结构。"
        )
    raise ValueError(
        f"镜像文件大小不匹配：实际 {size:,} 字节；要求为 {TRACK_SIZE:,} 字节（标准 ISO）或 {NRG_SIZE:,} 字节（带 NER5 尾标镜像）。"
    )


def hash_prefix(
    path: Path,
    limit: int,
    progress_cb: Callable[[float, str], None] | None = None,
    label: str = "正在校验源镜像 SHA-256...",
) -> str:
    h = hashlib.sha256()
    remaining = limit
    done = 0
    chunk_size = 4 * 1024 * 1024
    with path.open("rb") as fh:
        while remaining > 0:
            chunk = fh.read(min(chunk_size, remaining))
            if not chunk:
                raise EOFError(f"读取 {path} 时意外到达文件末尾（已读 {done:,} / {limit:,} 字节）")
            h.update(chunk)
            done += len(chunk)
            remaining -= len(chunk)
            if progress_cb:
                progress_cb(done / limit, label)
    return h.hexdigest()


def verify_source(
    source: Path,
    progress_cb: Callable[[float, str], None] | None = None,
) -> tuple[str, int]:
    fmt, limit = inspect_source(source)
    digest = hash_prefix(source, limit, progress_cb, "正在校验日版原盘 SHA-256...")
    if digest == PATCHED_SHA256:
        raise ValueError("该镜像已是 Chobits v1.0 简体中文汉化版镜像，无需重复打补丁。")
    if digest != SOURCE_SHA256:
        raise ValueError(
            f"源镜像校验失败！\n期待 SHA-256: {SOURCE_SHA256}\n实际 SHA-256: {digest}\n"
            "请确认使用的是原版日文正版转储镜像（SLPM-65255）。"
        )
    return fmt, limit


def apply_vcdiff(
    source: Path,
    patch_path: Path,
    output: Path,
    source_limit: int,
    progress_cb: Callable[[float, str], None] | None = None,
) -> str:
    """Apply an RFC 3284 VCDIFF (.xdelta) patch against the first source_limit bytes of source."""
    patch_bytes = patch_path.read_bytes()
    if len(patch_bytes) < 5 or patch_bytes[:4] != VCDIFF_MAGIC:
        raise ValueError("补丁文件头无效：不是标准的 VCDIFF (.xdelta) 格式。")

    hdr_ind = patch_bytes[4]
    if hdr_ind & 0x03:
        raise ValueError("本独立打补丁工具不支持带二次压缩或自定义编码表的 VCDIFF 补丁。")
    pos = 5
    if hdr_ind & 0x04:
        app_len, pos = _read_varint(patch_bytes, pos)
        pos += app_len

    total_patch = len(patch_bytes)
    mv = memoryview(patch_bytes)
    hasher = hashlib.sha256()

    tmp_out = output.with_name(output.name + ".patching.tmp")
    tmp_out.parent.mkdir(parents=True, exist_ok=True)
    bytes_written = 0

    try:
        with source.open("rb") as src_fh, tmp_out.open("wb") as out_fh:
            src_win_buf = b""
            src_win_base = -1

            while pos < total_patch:
                win_ind = patch_bytes[pos]
                pos += 1
                has_src = (win_ind & 0x01) != 0
                has_tgt = (win_ind & 0x02) != 0
                if has_src and has_tgt:
                    raise ValueError("VCDIFF 窗口标志异常（同时启用了 VCD_SOURCE 与 VCD_TARGET）。")

                src_len = 0
                src_pos = 0
                if has_src or has_tgt:
                    src_len, pos = _read_varint(patch_bytes, pos)
                    src_pos, pos = _read_varint(patch_bytes, pos)

                delta_len, pos = _read_varint(patch_bytes, pos)
                win_end = pos + delta_len

                tgt_len, pos = _read_varint(patch_bytes, pos)
                delta_ind = patch_bytes[pos]
                pos += 1
                if delta_ind != 0:
                    raise ValueError("VCDIFF 窗口启用了不支持的压缩分节。")

                data_len, pos = _read_varint(patch_bytes, pos)
                inst_len, pos = _read_varint(patch_bytes, pos)
                addr_len, pos = _read_varint(patch_bytes, pos)

                data_sec = mv[pos : pos + data_len]
                pos += data_len
                inst_sec = mv[pos : pos + inst_len]
                pos += inst_len
                addr_sec = mv[pos : pos + addr_len]
                pos += addr_len
                if pos != win_end:
                    raise ValueError("VCDIFF 窗口长度校验失败，补丁文件可能已损坏。")

                if has_src:
                    if src_pos + src_len > source_limit:
                        raise ValueError("VCDIFF 源窗口越界，输入镜像长度不足。")
                    if src_win_base != src_pos or len(src_win_buf) != src_len:
                        src_fh.seek(src_pos)
                        src_win_buf = src_fh.read(src_len)
                        if len(src_win_buf) != src_len:
                            raise EOFError("读取源镜像窗口失败。")
                        src_win_base = src_pos

                tgt = bytearray(tgt_len)
                dpos = 0
                ipos = 0
                apos = 0
                out_pos = 0
                cache = _AddressCache()

                def _exec(op: int, sz: int, mode: int) -> None:
                    nonlocal dpos, apos, out_pos, ipos
                    if op == _OP_NOOP:
                        return
                    if sz == 0:
                        sz, ipos = _read_varint(inst_sec, ipos)
                    if op == _OP_ADD:
                        tgt[out_pos : out_pos + sz] = data_sec[dpos : dpos + sz]
                        dpos += sz
                        out_pos += sz
                    elif op == _OP_RUN:
                        b = data_sec[dpos]
                        dpos += 1
                        tgt[out_pos : out_pos + sz] = bytes([b]) * sz
                        out_pos += sz
                    elif op == _OP_COPY:
                        here = src_len + out_pos
                        addr, apos = cache.decode(addr_sec, apos, here, mode)
                        if addr < src_len:
                            end = addr + sz
                            if end <= src_len:
                                tgt[out_pos : out_pos + sz] = src_win_buf[addr:end]
                                out_pos += sz
                            else:
                                take = src_len - addr
                                tgt[out_pos : out_pos + take] = src_win_buf[addr:src_len]
                                out_pos += take
                                rem = sz - take
                                for i in range(rem):
                                    tgt[out_pos] = tgt[i]
                                    out_pos += 1
                        else:
                            t_off = addr - src_len
                            if t_off + sz <= out_pos:
                                tgt[out_pos : out_pos + sz] = tgt[t_off : t_off + sz]
                                out_pos += sz
                            else:
                                for i in range(sz):
                                    tgt[out_pos] = tgt[t_off + i]
                                    out_pos += 1

                while ipos < inst_len:
                    opcode = inst_sec[ipos]
                    ipos += 1
                    op1, sz1, m1, op2, sz2, m2 = _DEFAULT_TABLE[opcode]
                    _exec(op1, sz1, m1)
                    _exec(op2, sz2, m2)

                if out_pos != tgt_len:
                    raise ValueError(f"VCDIFF 解码长度不匹配：{out_pos} != {tgt_len}")

                out_fh.write(tgt)
                hasher.update(tgt)
                bytes_written += tgt_len
                if progress_cb:
                    progress_cb(min(1.0, bytes_written / TRACK_SIZE), f"正在写入汉化镜像... ({bytes_written / (1024 * 1024):.0f} / 2102 MB)")

        digest = hasher.hexdigest()
        if bytes_written != TRACK_SIZE or digest != PATCHED_SHA256:
            raise ValueError(
                f"输出镜像最终校验失败！\n实际大小: {bytes_written:,} B\n期待 SHA-256: {PATCHED_SHA256}\n实际 SHA-256: {digest}"
            )
        os.replace(tmp_out, output)
        return digest
    except Exception:
        if tmp_out.exists():
            try:
                tmp_out.unlink()
            except OSError:
                pass
        raise


def patch_image(
    source: Path,
    output: Path | None = None,
    patch_path: Path | None = None,
    force: bool = False,
    progress_cb: Callable[[float, str], None] | None = None,
) -> tuple[Path, str, str]:
    """Validate source image, apply v1.0 patch, verify SHA-256, and return (output_path, fmt, sha256)."""
    source = source.resolve()
    resolved_patch = patch_path.resolve() if patch_path else find_default_patch()
    if resolved_patch is None or not resolved_patch.is_file():
        raise FileNotFoundError(
            f"未找到补丁文件：{patch_path or DEFAULT_PATCH_NAME}\n"
            f"请将 {DEFAULT_PATCH_NAME} 放在本程序同一目录，或通过 --patch 手动指定。"
        )

    resolved_out = output.resolve() if output else source.with_name(DEFAULT_OUT_NAME)
    if resolved_out == source:
        raise ValueError("输出路径不能与源镜像相同，请另存为新文件名。")
    if resolved_out.exists() and not force:
        raise FileExistsError(f"输出文件已存在：{resolved_out}（如需覆盖请加上 --force）")

    fmt, limit = verify_source(source, progress_cb=lambda frac, msg: progress_cb(frac * 0.45, msg) if progress_cb else None)
    digest = apply_vcdiff(
        source,
        resolved_patch,
        resolved_out,
        source_limit=limit,
        progress_cb=lambda frac, msg: progress_cb(0.45 + frac * 0.55, msg) if progress_cb else None,
    )
    if progress_cb:
        progress_cb(1.0, "汉化镜像生成并校验完成！")
    return resolved_out, fmt, digest


def run_cli(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=APP_TITLE)
    parser.add_argument("source", nargs="?", type=Path, help="原版日版 PS2 镜像路径（.iso，支持 2,204,073,984 B 或 2,204,074,140 B）")
    parser.add_argument("-o", "--out", type=Path, help=f"输出汉化 ISO 路径（默认同目录 {DEFAULT_OUT_NAME}）")
    parser.add_argument("-p", "--patch", type=Path, help=f"指定 .xdelta 补丁文件（默认同目录 {DEFAULT_PATCH_NAME}）")
    parser.add_argument("-f", "--force", action="store_true", help="覆盖已存在的输出文件")
    parser.add_argument("--verify-only", action="store_true", help="仅校验输入镜像是否为支持的日版原盘")
    args = parser.parse_args(argv)

    if args.source is None:
        return launch_gui()

    try:
        if args.verify_only:
            fmt, _ = verify_source(args.source)
            print(f"[OK] 原盘校验通过：{fmt}")
            print(f"     SHA-256 = {SOURCE_SHA256}")
            return 0

        def _cli_progress(frac: float, msg: str) -> None:
            pct = int(frac * 100)
            if pct in (0, 25, 45, 70, 90, 100):
                print(f"[{pct:3d}%] {msg}")

        out_path, fmt, digest = patch_image(
            args.source,
            output=args.out,
            patch_path=args.patch,
            force=args.force,
            progress_cb=_cli_progress,
        )
        print(f"[OK] 源盘格式：{fmt}")
        print(f"[OK] 输出文件：{out_path}")
        print(f"[OK] 校验哈希：{digest}")
        return 0
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1


def launch_gui() -> int:
    try:
        import tkinter as tk
        from tkinter import filedialog, messagebox, ttk
    except Exception as exc:
        print(f"无法启动图形界面 ({exc})，请通过命令行参数使用。", file=sys.stderr)
        return 2

    root = tk.Tk()
    root.title(APP_TITLE)
    root.geometry("680x420")
    root.resizable(False, False)

    default_patch = find_default_patch()
    src_var = tk.StringVar()
    patch_var = tk.StringVar(value=str(default_patch) if default_patch else "")
    out_var = tk.StringVar()
    status_var = tk.StringVar(value="请选择日版《Chobits ～只属于唧的人～》(SLPM-65255) 原始镜像文件。")
    prog_var = tk.DoubleVar(value=0.0)

    frame = ttk.Frame(root, padding=16)
    frame.pack(fill="both", expand=True)

    ttk.Label(frame, text=APP_TITLE, font=("Microsoft YaHei UI", 12, "bold")).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 6))
    ttk.Label(
        frame,
        text="自动兼容标准 ISO (2,204,073,984 B) 与含 NER5 尾标镜像 (2,204,074,140 B)，内置双重 SHA-256 校验。",
        foreground="#555555",
    ).grid(row=1, column=0, columnspan=3, sticky="w", pady=(0, 14))

    def _browse_src() -> None:
        p = filedialog.askopenfilename(
            title="选择日版原盘镜像",
            filetypes=[("PS2 镜像 (*.iso;*.nrg)", "*.iso;*.nrg"), ("所有文件", "*.*")],
        )
        if p:
            src_var.set(p)
            if not out_var.get().strip():
                out_var.set(str(Path(p).with_name(DEFAULT_OUT_NAME)))

    def _browse_patch() -> None:
        p = filedialog.askopenfilename(
            title="选择 .xdelta 补丁文件",
            filetypes=[("xdelta 补丁 (*.xdelta)", "*.xdelta"), ("所有文件", "*.*")],
        )
        if p:
            patch_var.set(p)

    def _browse_out() -> None:
        p = filedialog.asksaveasfilename(
            title="保存汉化镜像位置",
            defaultextension=".iso",
            initialfile=DEFAULT_OUT_NAME,
            filetypes=[("PS2 ISO 镜像 (*.iso)", "*.iso")],
        )
        if p:
            out_var.set(p)

    for r, (lbl, var, cb) in enumerate(
        [
            ("日版原盘镜像：", src_var, _browse_src),
            ("汉化补丁文件：", patch_var, _browse_patch),
            ("输出汉化镜像：", out_var, _browse_out),
        ],
        start=2,
    ):
        ttk.Label(frame, text=lbl).grid(row=r, column=0, sticky="w", pady=6)
        ttk.Entry(frame, textvariable=var, width=56).grid(row=r, column=1, sticky="ew", padx=(4, 8), pady=6)
        ttk.Button(frame, text="浏览...", command=cb, width=10).grid(row=r, column=2, pady=6)

    frame.columnconfigure(1, weight=1)

    ttk.Separator(frame, orient="horizontal").grid(row=5, column=0, columnspan=3, sticky="ew", pady=14)
    pbar = ttk.Progressbar(frame, variable=prog_var, maximum=100.0)
    pbar.grid(row=6, column=0, columnspan=3, sticky="ew", pady=(0, 8))

    status_lbl = ttk.Label(frame, textvariable=status_var, wraplength=630, justify="left")
    status_lbl.grid(row=7, column=0, columnspan=3, sticky="w", pady=(0, 14))

    info_box = tk.Text(frame, height=5, width=78, state="normal", font=("Consolas", 9))
    info_box.insert(
        "1.0",
        f"版本：{VERSION} (PS2 文本完全汉化版，不含内嵌贴图/视频重压)\n"
        f"目标光盘：SLPM-65255  ちょびっツ ～ちぃだけのヒト～\n"
        f"源盘 SHA-256：{SOURCE_SHA256}\n"
        f"成品 SHA-256：{PATCHED_SHA256}",
    )
    info_box.configure(state="disabled")
    info_box.grid(row=8, column=0, columnspan=3, sticky="ew", pady=(0, 12))

    run_btn = ttk.Button(frame, text="开始校验并生成汉化 ISO", width=26)
    run_btn.grid(row=9, column=0, columnspan=3)

    def _on_start() -> None:
        src_s = src_var.get().strip()
        patch_s = patch_var.get().strip()
        out_s = out_var.get().strip()
        if not src_s:
            messagebox.showwarning("缺少输入", "请先选择日版原盘镜像文件。")
            return
        src_p = Path(src_s)
        patch_p = Path(patch_s) if patch_s else None
        out_p = Path(out_s) if out_s else src_p.with_name(DEFAULT_OUT_NAME)
        overwrite = False
        if out_p.exists():
            if not messagebox.askyesno("覆盖确认", f"目标文件已存在：\n{out_p}\n\n是否覆盖？"):
                return
            overwrite = True

        run_btn.configure(state="disabled")

        def _worker() -> None:
            def _upd(frac: float, msg: str) -> None:
                root.after(0, lambda: (prog_var.set(frac * 100.0), status_var.set(msg)))

            try:
                final_out, fmt, digest = patch_image(src_p, output=out_p, patch_path=patch_p, force=overwrite, progress_cb=_upd)
                root.after(
                    0,
                    lambda: (
                        run_btn.configure(state="normal"),
                        messagebox.showinfo(
                            "汉化完成",
                            f"已成功生成并校验 PS2 汉化镜像！\n\n源格式：{fmt}\n输出位置：{final_out}\nSHA-256：{digest}",
                        ),
                    ),
                )
            except Exception as exc:
                msg_err = str(exc)
                root.after(
                    0,
                    lambda: (
                        run_btn.configure(state="normal"),
                        prog_var.set(0.0),
                        status_var.set(f"失败：{msg_err}"),
                        messagebox.showerror("处理失败", msg_err),
                    ),
                )

        threading.Thread(target=_worker, daemon=True).start()

    run_btn.configure(command=_on_start)
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(run_cli())
