import io
import zipfile
from pathlib import Path

# Load final ELF from zh-final ISO
with open("local/ps2/SLPM-65255-zh-final.iso", "rb") as f:
    f.seek(1011 * 2048)
    zh_elf = f.read(3318972)

elf_seg0 = zh_elf[0x80 : 0x80 + 0x1e9a00]
print(f"Segment 0 size to sync: {len(elf_seg0)} bytes")

sstate_dir = Path("local/pcsx2/sstates")
updated_files = 0

for p2s_path in sstate_dir.glob("SLPM-65255 (60A2E01A)*.p2s"):
    if not zipfile.is_zipfile(p2s_path):
        continue
    
    print(f"Syncing {p2s_path.name}...")
    # Read existing entries
    entries = {}
    with zipfile.ZipFile(p2s_path, 'r') as z:
        for name in z.namelist():
            entries[name] = z.read(name)
            
    if 'eeMemory.bin' not in entries:
        print(f"  eeMemory.bin not found in {p2s_path.name}, skipping")
        continue
        
    ee_mem = bytearray(entries['eeMemory.bin'])
    # Patch Segment 0 into eeMemory at 0x100000
    ee_mem[0x100000 : 0x100000 + len(elf_seg0)] = elf_seg0
    entries['eeMemory.bin'] = bytes(ee_mem)
    
    # Write back to zip
    with zipfile.ZipFile(p2s_path, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for name, data in entries.items():
            z.writestr(name, data)
            
    updated_files += 1

print(f"Successfully synced {updated_files} save state files with final ELF memory!")
