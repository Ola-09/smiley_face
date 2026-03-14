# run_all.py - entry point for the exe
import sys
import os

# Add payloads folder to sys.path so modules can be imported
payloads_dir = os.path.join(os.path.dirname(__file__), "payloads")
sys.path.insert(0, payloads_dir)

# Import and run launcher
from payloads.launcher import main

if __name__ == "__main__":
    # You can hardcode mode here or keep launcher logic
    # Example: run everything silently
    sys.argv = [sys.argv[0], "all"]  # simulates python launcher.py all
    main()