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

def send_pad(cmd_str):
    with CMD_FILE.open('a', encoding='utf-8') as f:
        f.write(cmd_str + '\n')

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
    print("Loading Slot 3...")
    pine.load_state(3)
    time.sleep(2.0)
    
    print("Step 1: Touch Chii (press B 300)...")
    send_pad("press B 300")
    time.sleep(1.2)
    print(f"State: {read_u16(STATE_ADDR)}")
    
    print("Step 2: Dismiss dialogue (press B 250 x3)...")
    for _ in range(3):
        send_pad("press B 250")
        time.sleep(0.6)
    print(f"State: {read_u16(STATE_ADDR)}")
    
    print("Step 3: Press Y 400 (Triangle)...")
    send_pad("press Y 400")
    time.sleep(1.2)
    st = read_u16(STATE_ADDR)
    print(f"State after Y: {st}")
    save_and_grab(9, "seq_01_menu_y")
    
    # Save the opened menu state to Slot 1 so we can reload it anytime!
    if st == 17 or st == 18:
        print("Menu is OPEN! Saving opened menu state to Slot 1...")
        pine.save_state(1)
        save_and_grab(1, "menu_opened_slot1")

if __name__ == "__main__":
    main()
