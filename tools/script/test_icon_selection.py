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
ICON_SEL_ADDR = 0x002e9cd8
CX_ADDR = 0x00408a0a
CY_ADDR = 0x00408a0e

def send_pad(cmd_str):
    with CMD_FILE.open('a', encoding='utf-8') as f:
        f.write(cmd_str + '\n')

def read_u8(addr):
    r = pine.send(bytes([0x00]) + struct.pack('<I', addr))
    return r[1]

def write_u8(addr, val):
    pine.send(bytes([0x00]) + struct.pack('<I', addr) + bytes([val]))

def write_s16(addr, val):
    pine.send(bytes([0x01]) + struct.pack('<I', addr) + struct.pack('<h', val))

def read_u16(addr):
    r = pine.send(bytes([0x01]) + struct.pack('<I', addr))
    return struct.unpack('<H', r[1:3])[0]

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
            if pine.crc():
                return
        except Exception:
            pass

def main():
    ensure_running()
    print("Loading Slot 3 (Room mode)...")
    pine.load_state(3)
    time.sleep(2.0)
    
    # Open Menu
    print("Opening menu with Triangle...")
    send_pad("press Y 300")
    time.sleep(1.5)
    
    cur_sel = read_u8(ICON_SEL_ADDR)
    st = read_u16(STATE_ADDR)
    print(f"Menu open: st={st}, current iconm_select={cur_sel}")
    save_and_grab(9, "icon_test_01_opened")
    
    # Test setting iconm_select = 6 (Outing Key)
    print("Writing iconm_select = 6 (Outing Key)...")
    write_u8(ICON_SEL_ADDR, 6)
    time.sleep(1.0)
    save_and_grab(9, "icon_test_02_set_outing")
    
    # Now press Circle (B) to activate Outing
    print("Pressing Circle (B)...")
    send_pad("press B 300")
    time.sleep(2.0)
    st = read_u16(STATE_ADDR)
    print(f"After confirm: st={st}")
    save_and_grab(9, "icon_test_03_after_b")

if __name__ == "__main__":
    main()
