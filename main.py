import os
import sys

from PySide6.QtWidgets import QApplication
from app.main import MainWindow


def _has_display():
    if not sys.platform.startswith("linux"):
        return True
    if os.environ.get("QT_QPA_PLATFORM") in {"offscreen", "minimal", "vnc"}:
        return True
    return bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))


def main():
    if not _has_display():
        print(
            "Cannot start the GUI: no Linux display server is available. "
            "Run this from a desktop session with X11/Wayland forwarding, "
            "or configure a virtual display.",
            file=sys.stderr,
        )
        return 1

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())