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

ISO_PATH = ROOT / "local/ps2/SLPM-65255-zh-final.iso"
LOG_PATH = ROOT / "local/ps2/run.log"
PCSX2_EXE = ROOT / "local/pcsx2/pcsx2-qt.exe"
CMD_FILE = ROOT / "local/tmp/vpad.cmd"

GP = 0x2f05f0
PTR_ADDR = GP - 0x68d4
STATE_ADDR = GP - 27100
TXT_ADDR = GP - 0x68c0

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
                time.sleep(3.0)
                return
        except Exception:
            pass
    raise RuntimeError("Failed to boot PCSX2!")

def main():
    ensure_running()
    print("Loading Slot 8 (step 110 state)...")
    pine.load_state(8)
    time.sleep(2.0)
    
    ptr, st, txt = get_engine_state()
    p_val = ptr or 0
    print(f"Starting state: ptr=0x{p_val:08x}, state={st}, text_id={txt}")
    
    milestones = []
    prev_ptr = ptr
    stall_count = 0
    
    for step in range(111, 230):
        send_pad("press B 250")
        time.sleep(0.8)
        
        ptr, st, txt = get_engine_state()
        p_val = ptr or 0
        
        if ptr == prev_ptr:
            stall_count += 1
        else:
            stall_count = 0
        prev_ptr = ptr
        
        if stall_count >= 5:
            print(f"  [Notice] Stalled at step {step}, sending extra B confirm...")
            send_pad("press B 400")
            time.sleep(1.0)
            stall_count = 0
            
        if step % 15 == 0 or st == 0:
            print(f"  [Step {step:03d}] ptr=0x{p_val:08x}, state={st}, text_id={txt}")
            
        if step in (125, 145, 165, 185):
            shot_name = f"final_adv_step{step}"
            shot.grab(shot_name)
            milestones.append(f"{shot_name}.png")
            
        if st == 0 and step > 120:
            print(f"-> Scene transition detected at step {step} (state=0)!")
            time.sleep(2.5)
            shot.grab("final_11_scene_transition")
            milestones.append("final_11_scene_transition.png")
            
            # Send extra B to advance into next scene/schedule
            for _ in range(8):
                send_pad("press B 300")
                time.sleep(0.8)
            time.sleep(1.5)
            shot.grab("final_12_next_scene")
            milestones.append("final_12_next_scene.png")
            break
            
    # Save final State 9
    pine.save_state(9)
    print("Saved state to Slot 9!")
    shot.grab("final_13_end_state")
    milestones.append("final_13_end_state.png")
    
    print("Captured milestones:", milestones)

if __name__ == "__main__":
    main()
