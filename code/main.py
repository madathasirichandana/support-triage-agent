"""
Entry point — runs the support triage agent on support_tickets.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from agent import process_csv, interactive_mode

if __name__ == "__main__":
    if "--interactive" in sys.argv:
        interactive_mode()
    else:
        base = Path(__file__).parent.parent
        inp = str(base / "support_tickets" / "support_tickets.csv")
        out = str(base / "support_tickets" / "output.csv")
        process_csv(inp, out)
