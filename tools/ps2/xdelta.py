"""Pure-Python RFC 3284 VCDIFF (.xdelta) encoder and applier for fixed-offset ISO patches.

Produces standard VCDIFF (hdr_ind=0x00, VCD_SOURCE windows <= 8 MiB) without
secondary compression, compatible with Delta Patcher / xdelta3 decoders as well
as the bundled NRG-aware patcher.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import zlib
from pathlib import Path

MAGIC = b"\xd6\xc3\xc4\x00"
HDR_IND = 0x00

VCD_DECOMPRESS = 0x01
VCD_CODETABLE = 0x02
VCD_APPHEADER = 0x04

VCD_SOURCE = 0x01
VCD_TARGET = 0x02
VCD_ADLER32 = 0x04

DEFAULT_WINDOW_SIZE = 8 * 1024 * 1024  # 8 MiB (matches xdelta3 default max window)
CHUNK_SIZE = 8 * 1024 * 1024
MIN_COPY_GAP = 8


class VcdiffError(Exception):
    """Raised on malformed or unsupported VCDIFF patch streams."""


def _encode_uvarint(value: int) -> bytes:
    if value < 0:
        raise ValueError(f"Negative integer in VCDIFF: {value}")
    chunks = [value & 0x7F]
    value >>= 7
    while value:
        chunks.append((value & 0x7F) | 0x80)
        value >>= 7
    chunks.reverse()
    return bytes(chunks)


def _read_uvarint(stream: io.BufferedReader | io.BytesIO) -> int:
    value = 0
    while True:
        raw = stream.read(1)
        if not raw:
            raise EOFError("Unexpected EOF while reading VCDIFF integer")
        byte = raw[0]
        value = (value << 7) | (byte & 0x7F)
        if not (byte & 0x80):
            return value


def _build_default_code_table() -> list[tuple[tuple[str, int, int], tuple[str, int, int]]]:
    """RFC 3284 Section 5.6 default instruction code table (256 entries)."""
    nop = ("NOOP", 0, 0)
    table: list[tuple[tuple[str, int, int], tuple[str, int, int]]] = [(("RUN", 0, 0), nop)]
    for size in range(0, 18):
        table.append((("ADD", size, 0), nop))
    for mode in range(9):
        table.append((("COPY", 0, mode), nop))
        for size in range(4, 19):
            table.append((("COPY", size, mode), nop))
    for mode in range(6):
        for add_sz in range(1, 5):
            for copy_sz in range(4, 7):
                table.append((("ADD", add_sz, 0), ("COPY", copy_sz, mode)))
    for mode in range(6, 9):
        for add_sz in range(1, 5):
            table.append((("ADD", add_sz, 0), ("COPY", 4, mode)))
    for mode in range(9):
        table.append((("COPY", 4, mode), ("ADD", 1, 0)))
    assert len(table) == 256
    return table


DEFAULT_CODE_TABLE = _build_default_code_table()


class _AddressCache:
    """RFC 3284 Section 5.3 near/same address cache."""

    def __init__(self, s_near: int = 4, s_same: int = 3) -> None:
        self.s_near = s_near
        self.s_same = s_same
        self.near = [0] * s_near
        self.next_slot = 0
        self.same = [0] * (s_same * 256)

    def update(self, addr: int) -> None:
        if self.s_near > 0:
            self.near[self.next_slot] = addr
            self.next_slot = (self.next_slot + 1) % self.s_near
        if self.s_same > 0:
            self.same[addr % (self.s_same * 256)] = addr

    def decode(self, here: int, mode: int, addr_stream: io.BytesIO) -> int:
        if mode == 0:  # VCD_SELF
            addr = _read_uvarint(addr_stream)
        elif mode == 1:  # VCD_HERE
            addr = here - _read_uvarint(addr_stream)
        elif 2 <= mode < 2 + self.s_near:
            addr = self.near[mode - 2] + _read_uvarint(addr_stream)
        else:
            m = mode - (2 + self.s_near)
            if not 0 <= m < self.s_same:
                raise VcdiffError(f"Unsupported address mode: {mode}")
            b = addr_stream.read(1)
            if not b:
                raise VcdiffError("Truncated VCDIFF address stream")
            addr = self.same[m * 256 + b[0]]
        if addr < 0 or addr >= here:
            raise VcdiffError(f"Decoded VCDIFF address out of bounds: {addr} (here={here})")
        self.update(addr)
        return addr


def _emit_copy(inst: bytearray, addr_buf: bytearray, cache: _AddressCache, here: int, pos: int, length: int) -> None:
    if 4 <= length <= 18:
        inst.append(19 + (length - 3))
    else:
        inst.append(19)
        inst.extend(_encode_uvarint(length))
    # Mode 0 (VCD_SELF) always encodes the exact source-window offset `pos`
    addr_buf.extend(_encode_uvarint(pos))
    cache.update(pos)


def _emit_add(inst: bytearray, data_buf: bytearray, payload: bytes) -> None:
    length = len(payload)
    if 1 <= length <= 17:
        inst.append(1 + length)
    else:
        inst.append(1)
        inst.extend(_encode_uvarint(length))
    data_buf.extend(payload)


def _encode_window(src_win: bytes, dst_win: bytes, src_pos: int) -> bytes:
    """Encode a single VCD_SOURCE window assuming in-place / aligned unchanged regions."""
    data_buf = bytearray()
    inst_buf = bytearray()
    addr_buf = bytearray()
    cache = _AddressCache()
    n_src = len(src_win)
    n_dst = len(dst_win)

    if src_win == dst_win:
        _emit_copy(inst_buf, addr_buf, cache, n_src, 0, n_dst)
    else:
        n_common = min(n_src, n_dst)
        i = 0
        while i < n_common:
            if src_win[i] == dst_win[i]:
                start = i
                while i < n_common and src_win[i] == dst_win[i]:
                    i += 1
                _emit_copy(inst_buf, addr_buf, cache, n_src + start, start, i - start)
                continue
            diff_start = i
            i += 1
            while i < n_common:
                if src_win[i] != dst_win[i]:
                    i += 1
                    continue
                j = i
                while j < n_common and src_win[j] == dst_win[j] and (j - i) < MIN_COPY_GAP:
                    j += 1
                if j < n_common and src_win[j] == dst_win[j]:
                    break
                i = j + 1 if j < n_common else n_common
            _emit_add(inst_buf, data_buf, dst_win[diff_start:i])
        if i < n_dst:
            _emit_add(inst_buf, data_buf, dst_win[i:n_dst])

    delta_body = bytearray()
    delta_body.extend(_encode_uvarint(n_dst))
    delta_body.append(0x00)  # Delta_Indicator = 0 (uncompressed sections)
    delta_body.extend(_encode_uvarint(len(data_buf)))
    delta_body.extend(_encode_uvarint(len(inst_buf)))
    delta_body.extend(_encode_uvarint(len(addr_buf)))
    delta_body.extend(data_buf)
    delta_body.extend(inst_buf)
    delta_body.extend(addr_buf)

    win = bytearray()
    win.append(VCD_SOURCE)
    win.extend(_encode_uvarint(n_src))
    win.extend(_encode_uvarint(src_pos))
    win.extend(_encode_uvarint(len(delta_body)))
    win.extend(delta_body)
    return bytes(win)


def make_xdelta(source: Path, target: Path, patch: Path, window_size: int = DEFAULT_WINDOW_SIZE) -> dict:
    """Create a standard RFC 3284 .xdelta file transforming `source` into `target`."""
    src_size = source.stat().st_size
    dst_size = target.stat().st_size
    windows = 0
    changed_windows = 0
    src_hash = hashlib.sha256()
    dst_hash = hashlib.sha256()

    patch.parent.mkdir(parents=True, exist_ok=True)
    with source.open("rb") as sf, target.open("rb") as df, patch.open("wb") as pf:
        pf.write(MAGIC)
        pf.write(bytes([HDR_IND]))
        offset = 0
        while offset < dst_size:
            dst_win = df.read(window_size)
            src_win = sf.read(min(window_size, max(0, src_size - offset)))
            dst_hash.update(dst_win)
            src_hash.update(src_win)
            if src_win != dst_win:
                changed_windows += 1
            pf.write(_encode_window(src_win, dst_win, offset))
            windows += 1
            offset += len(dst_win)
        # Ensure source SHA-256 covers any tail past dst_size if source were larger
        while True:
            tail = sf.read(CHUNK_SIZE)
            if not tail:
                break
            src_hash.update(tail)

    return {
        "source_bytes": src_size,
        "target_bytes": dst_size,
        "source_sha256": src_hash.hexdigest(),
        "target_sha256": dst_hash.hexdigest(),
        "patch_bytes": patch.stat().st_size,
        "windows": windows,
        "changed_windows": changed_windows,
    }


def apply_xdelta(source: Path, patch: Path, output: Path, source_limit: int | None = None) -> dict:
    """Apply an RFC 3284 .xdelta patch to `source` (optionally capped at `source_limit` bytes)."""
    src_size = source_limit if source_limit is not None else source.stat().st_size
    out_hash = hashlib.sha256()
    total_written = 0

    output.parent.mkdir(parents=True, exist_ok=True)
    with source.open("rb") as sf, patch.open("rb") as pf, output.open("wb") as out:
        magic = pf.read(4)
        if magic != MAGIC:
            raise VcdiffError("Not a valid VCDIFF (.xdelta) patch file")
        hdr = pf.read(1)
        if not hdr:
            raise VcdiffError("Truncated VCDIFF header")
        hdr_ind = hdr[0]
        if hdr_ind & VCD_DECOMPRESS:
            raise VcdiffError("Unsupported VCDIFF secondary compressor")
        if hdr_ind & VCD_CODETABLE:
            raise VcdiffError("Unsupported custom VCDIFF code table")
        if hdr_ind & VCD_APPHEADER:
            app_len = _read_uvarint(pf)
            if len(pf.read(app_len)) != app_len:
                raise VcdiffError("Truncated VCDIFF application header")

        while True:
            head = pf.read(1)
            if not head:
                break
            win_ind = head[0]
            src_seg = b""
            if win_ind & (VCD_SOURCE | VCD_TARGET):
                seg_len = _read_uvarint(pf)
                seg_pos = _read_uvarint(pf)
                if win_ind & VCD_SOURCE:
                    if seg_pos + seg_len > src_size:
                        raise VcdiffError("VCDIFF source window escapes input image")
                    sf.seek(seg_pos)
                    src_seg = sf.read(seg_len)
                    if len(src_seg) != seg_len:
                        raise VcdiffError("Unexpected EOF reading source segment")
                else:
                    if seg_pos + seg_len > total_written:
                        raise VcdiffError("VCDIFF target window escapes output")
                    out.flush()
                    with output.open("rb") as rf:
                        rf.seek(seg_pos)
                        src_seg = rf.read(seg_len)

            delta_len = _read_uvarint(pf)
            delta = pf.read(delta_len)
            if len(delta) != delta_len:
                raise VcdiffError("Truncated VCDIFF delta window")
            ds = io.BytesIO(delta)
            target_len = _read_uvarint(ds)
            delta_ind = ds.read(1)
            if not delta_ind or delta_ind[0] != 0:
                raise VcdiffError("Unsupported compressed VCDIFF window sections")
            len_data = _read_uvarint(ds)
            len_inst = _read_uvarint(ds)
            len_addr = _read_uvarint(ds)
            expected_adler = None
            if win_ind & VCD_ADLER32:
                adler_raw = ds.read(4)
                if len(adler_raw) != 4:
                    raise VcdiffError("Truncated VCDIFF Adler-32 field")
                expected_adler = int.from_bytes(adler_raw, "big")

            data_stream = io.BytesIO(ds.read(len_data))
            inst_stream = io.BytesIO(ds.read(len_inst))
            addr_stream = io.BytesIO(ds.read(len_addr))
            if (
                len(data_stream.getbuffer()) != len_data
                or len(inst_stream.getbuffer()) != len_inst
                or len(addr_stream.getbuffer()) != len_addr
            ):
                raise VcdiffError("Truncated VCDIFF window section payload")

            target = bytearray()
            cache = _AddressCache()
            n_src = len(src_seg)
            while inst_stream.tell() < len_inst:
                opcode = inst_stream.read(1)[0]
                for op, size, mode in DEFAULT_CODE_TABLE[opcode]:
                    if op == "NOOP":
                        continue
                    count = size if size != 0 else _read_uvarint(inst_stream)
                    if op == "ADD":
                        chunk = data_stream.read(count)
                        if len(chunk) != count:
                            raise VcdiffError("Truncated VCDIFF ADD data")
                        target.extend(chunk)
                    elif op == "RUN":
                        byte = data_stream.read(1)
                        if len(byte) != 1:
                            raise VcdiffError("Truncated VCDIFF RUN byte")
                        target.extend(byte * count)
                    elif op == "COPY":
                        here = n_src + len(target)
                        addr = cache.decode(here, mode, addr_stream)
                        if addr + count <= n_src:
                            target.extend(src_seg[addr : addr + count])
                        elif addr >= n_src and addr + count <= here:
                            target.extend(target[addr - n_src : addr - n_src + count])
                        else:
                            for k in range(count):
                                idx = addr + k
                                target.append(src_seg[idx] if idx < n_src else target[idx - n_src])
                    else:
                        raise VcdiffError(f"Unknown VCDIFF opcode: {op}")

            if len(target) != target_len:
                raise VcdiffError(f"Target window size mismatch: {len(target)} != {target_len}")
            if expected_adler is not None and (zlib.adler32(target) & 0xFFFFFFFF) != expected_adler:
                raise VcdiffError("VCDIFF Adler-32 checksum mismatch")

            out.write(target)
            out_hash.update(target)
            total_written += len(target)

    return {"output_bytes": total_written, "output_sha256": out_hash.hexdigest()}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_make = sub.add_parser("make", help="Create an RFC 3284 .xdelta patch")
    p_make.add_argument("source", type=Path)
    p_make.add_argument("target", type=Path)
    p_make.add_argument("patch", type=Path)

    p_apply = sub.add_parser("apply", help="Apply an RFC 3284 .xdelta patch")
    p_apply.add_argument("source", type=Path)
    p_apply.add_argument("patch", type=Path)
    p_apply.add_argument("output", type=Path)
    args = parser.parse_args()

    if args.cmd == "make":
        info = make_xdelta(args.source, args.target, args.patch)
        print(f"Wrote {args.patch} ({info['patch_bytes']:,} bytes, {info['changed_windows']}/{info['windows']} changed windows)")
        print(f"Target SHA-256: {info['target_sha256']}")
    else:
        info = apply_xdelta(args.source, args.patch, args.output)
        print(f"Wrote {args.output} ({info['output_bytes']:,} bytes)")
        print(f"Output SHA-256: {info['output_sha256']}")


if __name__ == "__main__":
    main()
