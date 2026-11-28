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

def get_engine_state():
    try:
        r_ptr = pine.send(bytes([0x02]) + struct.pack('<I', PTR_ADDR))
        ptr = struct.unpack('<I', r_ptr[1:5])[0]
        r_st = pine.send(bytes([0x01]) + struct.pack('<I', STATE_ADDR))
        st = struct.unpack('<H', r_st[1:3])[0]
        r_txt = pine.send(bytes([0x01]) + struct.pack('<I', TXT_ADDR))
        txt = struct.unpack('<h', r_txt[1:3])[0]
        return ptr, st, txt
    except Exception:
        return None, None, None

def main():
    print("Checking if PCSX2 is running...")
    try:
        c = pine.crc()
    except Exception:
        c = None
        
    if not c:
        print("Booting PCSX2...")
        DETACHED = 0x00000008
        subprocess.Popen([sys.executable, 'local/tmp/vpad2.py'], cwd=ROOT, creationflags=DETACHED)
        time.sleep(1.5)
        subprocess.Popen([
            str(PCSX2_EXE),
            '-portable',
            '-nofullscreen',
            '-logfile', str(LOG_PATH),
            str(ISO_PATH)
        ], cwd=PCSX2_EXE.parent, creationflags=DETACHED)
        for i in range(25):
            time.sleep(1.0)
            try:
                if pine.crc():
                    break
            except Exception:
                pass
                
    print("Loading Slot 8 (4月2日 step 110)...")
    pine.load_state(8)
    time.sleep(2.0)
    
    ptr, st, txt = get_engine_state()
    print(f"Loaded: ptr=0x{ptr:08x}, state={st}, txt={txt}")
    
    print("Advancing dialogue to reach April 3 room mode (state=0)...")
    for step in range(111, 205):
        send_pad("press B 250")
        time.sleep(0.7)
        ptr, st, txt = get_engine_state()
        if step % 15 == 0 or st == 0:
            print(f"  [Step {step:03d}] ptr=0x{ptr:08x}, state={st}, txt={txt}")
        if st == 0 and step > 130:
            print(f"Reached state=0 at step {step}!")
            time.sleep(2.0)
            break
            
    # Save to Slot 3
    print("Saving 4月3日 room exploration state to Slot 3...")
    pine.save_state(3)
    time.sleep(1.5)
    
    sstate_file = ROOT / "local/pcsx2/sstates/SLPM-65255 (60A2E01A).03.p2s"
    out_png = ROOT / "local/ps2/shots/day3_room_slot3.png"
    pine.screenshot_from_state(sstate_file, out_png)
    print(f"Saved and captured: {out_png}")

if __name__ == "__main__":
    main()
