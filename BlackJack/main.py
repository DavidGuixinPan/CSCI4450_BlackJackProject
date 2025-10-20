import sys
from ui.gui import run_gui
from ui.text_ui import run_text_ui

if __name__ == "__main__":
    # Check command line arguments
    if len(sys.argv) > 1 and sys.argv[1] == "--text":
        # Run text-based UI
        run_text_ui()
    else:
        # Run GUI by default
        run_gui()