"""Popeye Voodoo - Advanced Calculator"""

__version__ = "1.0.0"

# Windows-compatible imports
try:
    from popeye_voodoo.calc import calc
    from popeye_voodoo import __main__
except ImportError:
    pass

__all__ = ["calc"]