import ssl
import time
import urllib.request
import urllib.error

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
                        print("AWS Emulator is healthy.")
                        return True

            except (OSError,ssl.SSLError,urllib.error.URLError,TimeoutError):
                pass

        time.sleep(1)

    raise TimeoutError("AWS Emulator failed its health check. "
        "Run the logs command to investigate."
    )
