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

def send_pad(cmd_str):
    with CMD_FILE.open('a', encoding='utf-8') as f:
        f.write(cmd_str + '\n')

def read_u16(addr):
    r = pine.send(bytes([0x01]) + struct.pack('<I', addr))
    return struct.unpack('<H', r[1:3])[0]

def write_u16(addr, val):
    pine.send(bytes([0x01]) + struct.pack('<I', addr) + struct.pack('<H', val))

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
    print("Loading Slot 3 (April 3 Day 3 Room Mode)...")
    pine.load_state(3)
    time.sleep(2.0)
    
    st = read_u16(STATE_ADDR)
    ptr = read_u32(PTR_ADDR)
    print(f"Initial: st={st}, ptr=0x{ptr:08x}")
    
    # Write state = 80 (0x50) to advance time
    print("Writing mainroom_status = 80 (0x50)...")
    write_u16(STATE_ADDR, 80)
    time.sleep(1.5)
    
    st = read_u16(STATE_ADDR)
    ptr = read_u32(PTR_ADDR)
    print(f"After state 80 set: st={st}, ptr=0x{ptr:08x}")
    save_and_grab(9, "day3_time_adv_01")
    
    # If in dialogue or transition, step through
    print("Stepping forward 20 steps with B button...")
    for step in range(1, 21):
        send_pad("press B 250")
        time.sleep(0.7)
        st = read_u16(STATE_ADDR)
        ptr = read_u32(PTR_ADDR)
        if step % 5 == 0 or st != 80:
            print(f"  [Step {step:02d}] st={st}, ptr=0x{ptr:08x}")
            
    save_and_grab(9, "day3_time_adv_02")

if __name__ == "__main__":
    main()
