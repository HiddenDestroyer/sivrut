# free signals: https://194-242-56-10.sslip.io/m/gh
"""pytest config — make project root importable."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
