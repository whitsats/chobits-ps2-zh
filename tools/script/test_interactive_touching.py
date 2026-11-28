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
CX_ADDR = 0x00408a0a
CY_ADDR = 0x00408a0e

def send_pad(cmd_str):
    with CMD_FILE.open('a', encoding='utf-8') as f:
        f.write(cmd_str + '\n')

def read_u16(addr):
    r = pine.send(bytes([0x01]) + struct.pack('<I', addr))
    return struct.unpack('<H', r[1:3])[0]

def read_s16(addr):
    r = pine.send(bytes([0x01]) + struct.pack('<I', addr))
    return struct.unpack('<h', r[1:3])[0]

def read_u32(addr):
    r = pine.send(bytes([0x02]) + struct.pack('<I', addr))
    return struct.unpack('<I', r[1:5])[0]

def write_s16(addr, val):
    pine.send(bytes([0x01]) + struct.pack('<I', addr) + struct.pack('<h', val))

def get_engine_state():
    try:
        ptr = read_u32(PTR_ADDR)
        st = read_u16(STATE_ADDR)
        txt = read_s16(TXT_ADDR)
        cx = read_s16(CX_ADDR)
        cy = read_s16(CY_ADDR)
        return ptr, st, txt, cx, cy
    except Exception as e:
        return None, None, None, None, None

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
    print("=== Interactive Touching & Room System Verification ===")
    ensure_running()
    
    # Ensure running & load Slot 3 (April 3 Day 3 Room Mode)
    print("Loading Slot 3 (April 3 Room Exploration)...")
    pine.load_state(3)
    time.sleep(2.0)
    
    ptr, st, txt, cx, cy = get_engine_state()
    print(f"Initial State: st={st}, ptr=0x{ptr:08x}, cursor=({cx}, {cy})")
    
    # Action 1: Touch current position (Heart cursor near Chii's chest/arms)
    print("\n[Action 1] Touching Chii at current cursor position...")
    send_pad("press B 300")
    time.sleep(1.2)
    ptr, st, txt, cx, cy = get_engine_state()
    print(f"After Touch 1: st={st}, ptr=0x{ptr:08x}, txt={txt}")
    save_and_grab(9, "touch_01_body_reaction")
    
    # Dismiss dialogue if open
    print("Advancing dialogue...")
    for _ in range(5):
        send_pad("press B 250")
        time.sleep(0.6)
        ptr, st, txt, cx, cy = get_engine_state()
        if st == 0:
            print(f"Returned to exploration mode (st={st})")
            break
            
    # Action 2: Move cursor to Chii's head / ear handle (X=410, Y=220)
    print("\n[Action 2] Moving cursor to Chii's Head/Ear handle (410, 220)...")
    write_s16(CX_ADDR, 410)
    write_s16(CY_ADDR, 220)
    time.sleep(0.5)
    send_pad("press B 300")
    time.sleep(1.2)
    ptr, st, txt, cx, cy = get_engine_state()
    print(f"After Touch 2 (Head/Ear): st={st}, ptr=0x{ptr:08x}, txt={txt}")
    save_and_grab(9, "touch_02_head_reaction")
    
    for _ in range(5):
        send_pad("press B 250")
        time.sleep(0.6)
        ptr, st, txt, cx, cy = get_engine_state()
        if st == 0:
            print(f"Returned to exploration mode (st={st})")
            break

    # Action 3: Move cursor to Television on the left (X=50, Y=350)
    print("\n[Action 3] Moving cursor to Room Object: Television (50, 350)...")
    write_s16(CX_ADDR, 50)
    write_s16(CY_ADDR, 350)
    time.sleep(0.5)
    send_pad("press B 300")
    time.sleep(1.2)
    ptr, st, txt, cx, cy = get_engine_state()
    print(f"After Touch 3 (TV): st={st}, ptr=0x{ptr:08x}, txt={txt}")
    save_and_grab(9, "touch_03_tv_reaction")
    
    for _ in range(5):
        send_pad("press B 250")
        time.sleep(0.6)
        ptr, st, txt, cx, cy = get_engine_state()
        if st == 0:
            print(f"Returned to exploration mode (st={st})")
            break

    # Action 4: Test Menu / Action triggers
    # Try Triangle (Y), Square (X), Start
    print("\n[Action 4] Testing Menu triggers (Triangle / Y button)...")
    send_pad("press Y 300")
    time.sleep(1.2)
    ptr, st, txt, cx, cy = get_engine_state()
    print(f"After Triangle: st={st}, ptr=0x{ptr:08x}")
    save_and_grab(9, "touch_04_triangle_press")
    
    print("\n[Action 5] Testing Start button...")
    send_pad("press Start 300")
    time.sleep(1.2)
    ptr, st, txt, cx, cy = get_engine_state()
    print(f"After Start: st={st}, ptr=0x{ptr:08x}")
    save_and_grab(9, "touch_05_start_press")
    
    print("\nTesting completed successfully!")

if __name__ == "__main__":
    main()
