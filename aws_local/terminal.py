import os
import sys

_COLORS = {
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "cyan": "\033[96m",
}
_RESET = "\033[0m"


def colorize(text, color, *, stream=None):
    stream = stream or sys.stdout

    if "NO_COLOR" in os.environ or not stream.isatty():
        return text

    return f"{_COLORS[color]}{text}{_RESET}"