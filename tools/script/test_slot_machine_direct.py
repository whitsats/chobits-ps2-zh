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
WEEKLY_TIMER = GP - 26944       # 0x2e9cb0 (u16, weekly_count)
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

def write_u8(addr, val):
    payload = bytes([0x04]) + struct.pack('<I', addr) + bytes([val & 0xff])
    return pine.send(payload)

def write_u16(addr, val):
    payload = bytes([0x05]) + struct.pack('<I', addr) + struct.pack('<H', val & 0xffff)
    return pine.send(payload)

def read_u16(addr):
    r = pine.send(bytes([0x01]) + struct.pack('<I', addr))
    return struct.unpack('<H', r[1:3])[0]

def read_u8(addr):
    r = pine.send(bytes([0x00]) + struct.pack('<I', addr))
    return r[1]

def main():
    ensure_running()
    print("Loading Slot 9 (April 3)...")
    pine.load_state(9)
    time.sleep(2.0)
    
    # 1. First trigger weekly_init (state = 32) so graphics/objects are allocated
    print("Step 1: Setting state = 32 (weekly_init)...")
    write_u16(STATE_ADDR, 32)
    time.sleep(1.0)
    
    st = read_u16(STATE_ADDR)
    ws = read_u8(WEEKLY_STATUS)
    print(f"After init: state={st}, weekly_status={ws}")
    shot.grab("slot_game_01_init")
    
    # 2. Trigger weekly_slot_machine directly (weekly_status = 82, weekly_count = 0)
    print("Step 2: Forcing weekly_status = 82 (weekly_slot_machine mode)...")
    write_u8(WEEKLY_STATUS, 82)
    write_u16(WEEKLY_TIMER, 0)
    time.sleep(1.0)
    
    shot.grab("slot_game_02_spinning")
    
    # 3. Simulate spinning and player pressing stop
    print("Step 3: Capturing spinning reel frames...")
    for i in range(1, 6):
        time.sleep(0.5)
        shot.grab(f"slot_game_reel_frame{i}")
        st = read_u16(STATE_ADDR)
        ws = read_u8(WEEKLY_STATUS)
        print(f"  Frame {i}: state={st}, weekly_status={ws}")
        
    print("Step 4: Pressing B to stop reels...")
    for i in range(1, 8):
        send_pad("press B 250")
        time.sleep(0.8)
        shot.grab(f"slot_game_stopped_{i}")
        st = read_u16(STATE_ADDR)
        ws = read_u8(WEEKLY_STATUS)
        print(f"  Stop press {i}: state={st}, weekly_status={ws}")
        
    print("Step 5: Capturing bonus settlement & result...")
    time.sleep(1.5)
    shot.grab("slot_game_03_bonus_result")
    
    # Save test slot 10
    pine.save_state(10)
    print("Saved slot machine test state to Slot 10!")

if __name__ == "__main__":
    main()
