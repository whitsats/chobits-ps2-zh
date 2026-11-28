import os
import sys
import time
import struct
import subprocess
from pathlib import Path

ROOT = Path("D:/Code/Chobits").resolve()
os.chdir(ROOT)
sys.path.insert(0, str(ROOT / "local/tmp"))

import pine
import shot

GP = 0x2f05f0
STATE_ADDR = GP - 27100         # 0x2e9c14 (u16)
WEEKLY_STATUS = GP - 26940      # 0x2e9cb4 (u8)
WEEKLY_TIMER = GP - 26944       # 0x2e9cb0 (u16)
PTR_ADDR = GP - 0x68d4
TXT_ADDR = GP - 0x68c0
CMD_FILE = ROOT / "local/tmp/vpad.cmd"
ISO_PATH = ROOT / "local/ps2/SLPM-65255-zh-final.iso"
LOG_PATH = ROOT / "local/ps2/run.log"
PCSX2_EXE = ROOT / "local/pcsx2/pcsx2-qt.exe"

def send_pad(cmd_str):
    with CMD_FILE.open('a', encoding='utf-8') as f:
        f.write(cmd_str + '\n')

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
                time.sleep(2.0)
                return
        except Exception:
            pass
    raise RuntimeError("Failed to boot PCSX2!")

def get_engine_state():
    try:
        r_ptr = pine.send(bytes([0x02]) + struct.pack('<I', PTR_ADDR))
        ptr = struct.unpack('<I', r_ptr[1:5])[0]
        r_st = pine.send(bytes([0x01]) + struct.pack('<I', STATE_ADDR))
        st = struct.unpack('<H', r_st[1:3])[0]
        r_ws = pine.send(bytes([0x00]) + struct.pack('<I', WEEKLY_STATUS))
        ws = r_ws[1]
        return ptr, st, ws
    except Exception:
        return None, None, None

def main():
    ensure_running()
    print("Loading Slot 10 (Post-slot machine bonus state)...")
    pine.load_state(10)
    time.sleep(2.0)
    
    ptr, st, ws = get_engine_state()
    p_val = ptr or 0
    print(f"Starting state: ptr=0x{p_val:08x}, state={st}, weekly_status={ws}")
    shot.grab("sched_run_01_loaded")
    
    # Send confirm to dismiss bonus message and enter the week's execution
    print("Advancing through weekly execution...")
    milestones = []
    
    # We will loop for 100 steps, sending B button rapidly to advance dialogues & scenes
    prev_st = st
    prev_ws = ws
    
    for step in range(1, 120):
        send_pad("press B 200")
        time.sleep(0.6)
        
        ptr, st, ws = get_engine_state()
        p_val = ptr or 0
        
        # Log when state changes or periodically
        if st != prev_st or ws != prev_ws or step % 15 == 0:
            print(f"  [Step {step:03d}] ptr=0x{p_val:08x}, state={st}, weekly_status={ws}")
            prev_st = st
            prev_ws = ws
            
        if step in (5, 15, 30, 50, 75, 100):
            shot_name = f"sched_run_step{step}"
            shot.grab(shot_name)
            milestones.append(f"{shot_name}.png")
            
        # Check if weekly cycle finished and reached next week's schedule or event
        if ws == 0 and st == 32 and step > 20:
            print(f"-> Next week cycle reached at step {step}!")
            shot.grab("sched_run_next_week")
            milestones.append("sched_run_next_week.png")
            break
            
    # Save end state to Slot 11
    pine.save_state(11)
    print("Saved progress to Slot 11!")
    shot.grab("sched_run_slot11_end")
    milestones.append("sched_run_slot11_end.png")
    print("Milestones captured:", milestones)

if __name__ == "__main__":
    main()
