import sys, time, struct, subprocess
from pathlib import Path
from PIL import Image

ROOT = Path("D:/Code/Chobits").resolve()
sys.path.insert(0, str(ROOT / "local/tmp"))
import pine

ISO_PATH = ROOT / "local/ps2/SLPM-65255-zh-final.iso"
PCSX2_EXE = ROOT / "local/pcsx2/pcsx2-qt.exe"
LOG_PATH = ROOT / "local/ps2/run.log"

def cleanup():
    subprocess.run([
        "powershell", "-NoProfile", "-Command",
        "Get-Process -Name 'pcsx2-qt' -ErrorAction SilentlyContinue | Stop-Process -Force; "
        "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'vpad2.py' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"
    ], capture_output=True)
    time.sleep(1.0)

def boot():
    cleanup()
    DETACHED = 0x00000008
    subprocess.Popen([sys.executable, "local/tmp/vpad2.py"], cwd=ROOT, creationflags=DETACHED)
    time.sleep(1.5)
    subprocess.Popen([
        str(PCSX2_EXE),
        "-portable",
        "-nofullscreen",
        "-logfile", str(LOG_PATH),
        str(ISO_PATH)
    ], cwd=PCSX2_EXE.parent, creationflags=DETACHED)

    for i in range(30):
        time.sleep(1.0)
        try:
            c = pine.crc()
            if c:
                print(f"Booted in {i+1}s! CRC={c}")
                return
        except Exception:
            pass
    raise RuntimeError("Failed to boot PCSX2!")

def main():
    boot()
    print("Loading Slot 6...")
    pine.load_state(6)
    time.sleep(2.0)
    
    # Extract screenshot directly from slot 6 p2s file!
    sstate_file = ROOT / "local/pcsx2/sstates/SLPM-65255 (60A2E01A).06.p2s"
    out_png = ROOT / "local/ps2/shots/slot6_direct.png"
    pine.screenshot_from_state(sstate_file, out_png)
    print(f"Extracted screenshot from Slot 6: {out_png}")
    
    # Read state
    GP = 0x2f05f0
    STATE_ADDR = GP - 27100
    PTR_ADDR = GP - 0x68d4
    r_st = pine.send(bytes([0x01]) + struct.pack('<I', STATE_ADDR))
    st = struct.unpack('<H', r_st[1:3])[0]
    r_ptr = pine.send(bytes([0x02]) + struct.pack('<I', PTR_ADDR))
    ptr = struct.unpack('<I', r_ptr[1:5])[0]
    
    # Read cursor X and Y
    r_cx = pine.send(bytes([0x01]) + struct.pack('<I', 0x00408a0a))
    cx = struct.unpack('<h', r_cx[1:3])[0]
    r_cy = pine.send(bytes([0x01]) + struct.pack('<I', 0x00408a0e))
    cy = struct.unpack('<h', r_cy[1:3])[0]
    
    print(f"Slot 6: state={st}, ptr=0x{ptr:08x}, cursor=({cx}, {cy})")

if __name__ == "__main__":
    main()
