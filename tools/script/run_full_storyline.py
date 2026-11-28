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

def read_u16(addr):
    r = pine.send(bytes([0x01]) + struct.pack('<I', addr))
    return struct.unpack('<H', r[1:3])[0]

def read_u32(addr):
    r = pine.send(bytes([0x02]) + struct.pack('<I', addr))
    return struct.unpack('<I', r[1:5])[0]

def main():
    ensure_running()
    print("Loading Slot 5 (Post-slot bonus & event start)...")
    pine.load_state(5)
    time.sleep(2.0)
    
    milestones = []
    print("Advancing main storyline event step by step...")
    
    # We will advance 80 steps
    for step in range(1, 81):
        send_pad("press B 250")
        time.sleep(0.6)
        
        ptr = read_u32(PTR_ADDR)
        st = read_u16(STATE_ADDR)
        
        if step % 10 == 0:
            print(f"  [Step {step:02d}] state={st}, ptr=0x{ptr:08x}")
            shot_name = f"story_adv_p2_step{step}"
            shot.grab(shot_name)
            milestones.append(f"{shot_name}.png")
            
        # Send occasional extra confirm in case of choices or prompts
        if step in (25, 45, 65):
            send_pad("press B 400")
            time.sleep(0.5)
            
    # Save checkpoint to Slot 4
    pine.save_state(4)
    print("Saved advanced storyline state to Slot 4!")
    shot.grab("story_adv_checkpoint_slot4")
    milestones.append("story_adv_checkpoint_slot4.png")
    
    print("All milestones:", milestones)

if __name__ == "__main__":
    main()
