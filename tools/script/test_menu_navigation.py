import os, sys, time, struct, subprocess
from pathlib import Path

ROOT = Path("D:/Code/Chobits").resolve()
os.chdir(ROOT)
sys.path.insert(0, str(ROOT / "local/tmp"))

import pine

ISO_PATH = ROOT / "local/ps2/SLPM-65255-zh-final.iso"
LOG_PATH = ROOT / "local/ps2/run.log"
PCSX2_EXE = ROOT / "local/pcsx2/pcsx2-qt.exe"
CMD_FILE = ROOT / "local/tmp/vpad.cmd"

GP = 0x2f05f0
STATE_ADDR = GP - 27100
PTR_ADDR = GP - 0x68d4
TXT_ADDR = GP - 0x68c0

def send_pad(cmd_str):
    with CMD_FILE.open('a', encoding='utf-8') as f:
        f.write(cmd_str + '\n')

def read_u16(addr):
    r = pine.send(bytes([0x01]) + struct.pack('<I', addr))
    return struct.unpack('<H', r[1:3])[0]

def read_u32(addr):
    r = pine.send(bytes([0x02]) + struct.pack('<I', addr))
    return struct.unpack('<I', r[1:5])[0]

def get_engine_state():
    try:
        ptr = read_u32(PTR_ADDR)
        st = read_u16(STATE_ADDR)
        return ptr, st
    except Exception:
        return None, None

def save_and_grab(slot, name):
    pine.save_state(slot)
    time.sleep(1.0)
    sstate_file = ROOT / f"local/pcsx2/sstates/SLPM-65255 (60A2E01A).{slot:02d}.p2s"
    out_png = ROOT / f"local/ps2/shots/{name}.png"
    pine.screenshot_from_state(sstate_file, out_png)
    print(f"  -> Captured {out_png.name} (from Slot {slot})")
    return out_png

def ensure_running():
    try:
        if pine.crc():
            return
    except Exception:
        pass
    
    print("Launching vpad2 and PCSX2...")
    DETACHED = 0x00000008
    subprocess.Popen([sys.executable, 'local/tmp/vpad2.py'], cwd=ROOT, creationflags=DETACHED)
    time.sleep(1.0)
    subprocess.Popen([
        str(PCSX2_EXE),
        '-portable',
        '-nofullscreen',
        '-logfile', str(LOG_PATH),
        str(ISO_PATH)
    ], cwd=PCSX2_EXE.parent, creationflags=DETACHED)
    
    for i in range(30):
        time.sleep(1.0)
        try:
            c = pine.crc()
            if c:
                print(f"Booted in {i+1}s! CRC={c}")
                time.sleep(3.0)
                return
        except Exception:
            pass
    raise RuntimeError("Failed to boot PCSX2!")

def main():
    print("=== Testing Room Menu Navigation & Actions ===")
    ensure_running()
    print("Loading Slot 3 (April 3 Day 3 Room Mode)...")
    pine.load_state(3)
    time.sleep(2.0)
    
    # 1. Open Menu with Triangle
    print("Opening Menu with Triangle...")
    send_pad("press Y 300")
    time.sleep(1.2)
    ptr, st = get_engine_state()
    print(f"Menu opened: st={st}, ptr=0x{ptr:08x}")
    save_and_grab(9, "menu_01_food")
    
    # 2. Navigate to Icon 2 (Picture Book)
    print("Navigating to Icon 2 (Picture Book)...")
    send_pad("press Right 300")
    time.sleep(1.0)
    save_and_grab(9, "menu_02_book")
    
    # 3. Navigate to Icon 3 (PDM)
    print("Navigating to Icon 3 (PDM)...")
    send_pad("press Right 300")
    time.sleep(1.0)
    save_and_grab(9, "menu_03_pdm")
    
    # 4. Navigate to Icon 7 (Heart Key / Outing)
    print("Navigating to Icon 7 (Heart Key / Outing)...")
    for _ in range(4):
        send_pad("press Right 300")
        time.sleep(0.6)
    time.sleep(1.0)
    save_and_grab(9, "menu_07_outing_key")
    
    # 5. Press Circle (B) on Outing Key to trigger Outing / Map!
    print("Pressing Circle (B) on Outing Key...")
    send_pad("press B 300")
    time.sleep(1.5)
    ptr, st = get_engine_state()
    print(f"After Outing confirm: st={st}, ptr=0x{ptr:08x}")
    save_and_grab(9, "menu_08_outing_result")
    
    # Save checkpoint to Slot 2
    pine.save_state(2)
    print("Saved progress to Slot 2!")

if __name__ == "__main__":
    main()
