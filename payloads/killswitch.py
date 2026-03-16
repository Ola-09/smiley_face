# killswitch.py
import socket

def check_kill_switch(domain: str = "smileyface.killswitch", port: int = 80, timeout: int = 3) -> bool:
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