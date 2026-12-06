import json
import time
import urllib.error
import urllib.request

from .config import HEALTH_URL, STARTUP_TIMEOUT
from .terminal import colorize

RED = "\033[91m"
RESET = "\033[0m"


def wait_until_healthy():
    deadline = time.monotonic() + STARTUP_TIMEOUT

    while time.monotonic() < deadline:
        try:
            request = urllib.request.Request(HEALTH_URL)
            with urllib.request.urlopen(request, timeout=3) as response:
                body = json.loads(response.read().decode())
                if (
                    response.status == 200
                    and isinstance(body, dict)
                    and body.get("status") == "UP"
                ):
                    print(colorize("Floci is healthy.", "green"))
                    return True
        except (
            OSError,
            urllib.error.URLError,
            json.JSONDecodeError,
            TimeoutError,
        ):
            pass

        time.sleep(1)

    raise TimeoutError(
        f"{RED}Floci failed its health check. Run the logs command "
        f"to investigate.{RESET}"
    )
