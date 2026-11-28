import ssl
import time
import urllib.request
import urllib.error
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"
from .terminal import colorize
from .config import (
    CA_FILE,
    HEALTH_URL,
    STARTUP_TIMEOUT,
)


def wait_until_healthy():
    deadline = time.monotonic() + STARTUP_TIMEOUT

    while time.monotonic() < deadline:

        if CA_FILE.exists():

            try:
                context = ssl.create_default_context(cafile=str(CA_FILE))

                request = urllib.request.Request(HEALTH_URL)

                with urllib.request.urlopen(
                    request,
                    context=context,
                    timeout=3
                ) as response:

                    body = response.read().decode().strip()

                    if response.status == 200 and body == "ok":
                        print(colorize("✓ AWS Emulator is healthy.", "green"))
                        return True

            except (OSError,ssl.SSLError,urllib.error.URLError,TimeoutError):
                pass

        time.sleep(1)

    raise TimeoutError(f"{RED}✗ AWS Emulator failed its health check. "
    f"Run the logs command to investigate.{RESET}")
