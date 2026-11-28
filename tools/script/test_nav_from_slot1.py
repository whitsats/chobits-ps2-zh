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

def send_pad(cmd_str):
    with CMD_FILE.open('a', encoding='utf-8') as f:
        f.write(cmd_str + '\n')

def read_u8(addr):
    r = pine.send(bytes([0x00]) + struct.pack('<I', addr))
    return r[1]

def read_u16(addr):
    r = pine.send(bytes([0x01]) + struct.pack('<I', addr))
    return struct.unpack('<H', r[1:3])[0]

def read_u32(addr):
    r = pine.send(bytes([0x02]) + struct.pack('<I', addr))
    return struct.unpack('<I', r[1:5])[0]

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
    print("Loading Slot 1 (Menu Open)...")
    pine.load_state(1)
    time.sleep(2.0)
    
    st = read_u16(STATE_ADDR)
    sel = read_u8(ICON_SEL_ADDR)
    print(f"Initial: st={st}, iconm_select={sel}")
    
    # Try Left Analog Stick Right or D-Pad Right
    # Let's test D-Pad Right
    print("Testing D-Pad Right (press Right 200)...")
    send_pad("press Right 200")
    time.sleep(0.8)
    sel_after_dpad = read_u8(ICON_SEL_ADDR)
    print(f"After D-Pad Right: iconm_select={sel_after_dpad}")
    
    # If not changed, test Left Stick Right
    if sel_after_dpad == sel:
        print("Testing Left Stick Right (stick 32000 0 200)...")
        send_pad("stick 32000 0 200")
        time.sleep(0.8)
        sel_after_stick = read_u8(ICON_SEL_ADDR)
        print(f"After Stick Right: iconm_select={sel_after_stick}")
        
    # Also test Shoulder buttons (RB / R1)
    if read_u8(ICON_SEL_ADDR) == sel:
        print("Testing R1 button (press RB 200)...")
        send_pad("press RB 200")
        time.sleep(0.8)
        print(f"After RB: iconm_select={read_u8(ICON_SEL_ADDR)}")

    save_and_grab(9, "nav_test_result")

if __name__ == "__main__":
    main()
