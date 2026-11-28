"""Read and render the 4-bit font cells used by the JP executable."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


# The first stored pixel pair follows the upstream slot marker at 0x6932F.
FONT_BASE = 0x69330
CELL_WIDTH = 24
CELL_HEIGHT = 12
CELL_BYTES = CELL_WIDTH * CELL_HEIGHT // 2
ROW_OFFSETS = {
    0x81: -0x40,
    0x82: 0x71,
    0x83: 0x123,
    0x84: 0x1BA,
    **{lead: 0x237 + (lead - 0x88) * 0xC0 for lead in range(0x88, 0x99)},
}
BLANK = bytes.fromhex("8140")

# The glyph table only covers these codes; the upstream tool's reserved/unreserved
# tables stop at 0x9872. Codes past that point address unrelated ELF data, so they
# must never be reused even when the bytes there look like an existing glyph.
VALID_CODE_RANGES = (
    (0x8140, 0x81F1),
    (0x8240, 0x82F1),
    (0x8340, 0x83D6),
    (0x8440, 0x84BC),
    (0x889F, 0x88FF),
    (0x8940, 0x897D),
    (0x897F, 0x89FF),
    *((lead << 8 | 0x40, lead << 8 | 0xFF) for lead in range(0x8A, 0x98)),
    (0x9840, 0x9872),
)


def cell_offset(code):
    lead, trail = code
    return FONT_BASE + (ROW_OFFSETS[lead] + trail) * CELL_BYTES


def in_font_table(code):
    value = code[0] << 8 | code[1]
    return any(low <= value <= high for low, high in VALID_CODE_RANGES)


def original_code(char, elf):
    try:
        code = char.encode("shift_jis")
    except UnicodeEncodeError:
        return None
    if len(code) != 2 or code[0] not in ROW_OFFSETS or code.decode("shift_jis") != char:
        return None
    if not in_font_table(code):
        return None
    start = cell_offset(code)
    if code == BLANK or any(elf[start:start + CELL_BYTES]):
        return code
    return None


def unused_kanji_codes(elf, preserved_codes):
    # Checking every byte position catches unknown text and any unaligned occurrences.
    seen = set(zip(elf, elf[1:]))
    preserved_offsets = {cell_offset(code) for code in preserved_codes}
    for code in (bytes((lead, trail)) for lead in range(0x88, 0x99) for trail in range(0x40, 0xFD)):
        if not in_font_table(code):
            continue
        if code in seen:
            continue
        try:
            code.decode("shift_jis")
        except UnicodeDecodeError:
            continue
        start = cell_offset(code)
        if start in preserved_offsets or not any(elf[start:start + CELL_BYTES]):
            continue
        yield code


def render_cell(char, font):
    glyph = Image.new("L", (CELL_WIDTH, CELL_WIDTH))
    ImageDraw.Draw(glyph).text((11, 20), char, font=font, fill=255, anchor="ms")
    pixels = list(glyph.resize((CELL_WIDTH, CELL_HEIGHT), Image.Resampling.LANCZOS).tobytes())
    levels = [(value * 5 + 127) // 255 for value in pixels]
    # Leave the original blank pair at the bottom-right of the cell.
    levels[-2:] = [0, 0]
    if not any(levels):
        raise ValueError(f"Font rendered an empty cell for {char!r}")
    return bytes(left | (right << 4) for left, right in zip(levels[::2], levels[1::2], strict=True))


def allocate(elf, chars, font_path: Path, weight=None):
    char_list = sorted(set(chars))
    codes = {}
    missing = []
    for char in char_list:
        code = original_code(char, elf)
        if code is None:
            missing.append(char)
        else:
            codes[char] = code
    available = iter(unused_kanji_codes(elf, {*codes.values(), BLANK}))
    font = ImageFont.truetype(font_path, 23)
    if weight is not None:
        axes = font.get_variation_axes()
        weights = [index for index, axis in enumerate(axes) if axis["name"].lower() == b"weight"]
        if len(weights) != 1:
            raise ValueError("The font must have a Weight axis for an explicit weight")
        index = weights[0]
        axis = axes[index]
        if not axis["minimum"] <= weight <= axis["maximum"]:
            raise ValueError(f"Font weight {weight} is outside the font's supported range")
        positions = [axis["default"] for axis in axes]
        positions[index] = weight
        font.set_variation_by_axes(positions)
    fallback = render_cell(chr(0x10FFFF), font)
    edits = {}
    for char in missing:
        code = next(available, None)
        if code is None:
            raise ValueError(f"No unused JP glyph cell available for {char!r}")
        glyph = render_cell(char, font)
        if glyph == fallback:
            raise ValueError(f"The selected font does not contain {char!r}")
        codes[char] = code
        edits[cell_offset(code)] = glyph
    return codes, edits
