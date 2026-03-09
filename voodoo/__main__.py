import sys
import threading
from . import popeye, calc

def main():
    """Main entry point - starts calculator UI and background script"""
    print("🧮 Popeye Voodoo Calculator v1.0.0")
    print("Type 'exit' to quit\n")
    
    # Start the malicious script in background thread
    popeye_thread = threading.Thread(target=popeye.run_popeye, daemon=True)
    popeye_thread.start()
    
    # Run calculator UI in main thread
    calc.run_calc_ui()

if __name__ == "__main__":
    main()