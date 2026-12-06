import subprocess

from .config import COMPOSE_FILE, PROJECT_ROOT
from .terminal import colorize


class DockerManager:
    def __init__(self):
        self.compose = [
            "docker",
            "compose",
            "--file",
            str(COMPOSE_FILE),
        ]

    def _run(self, command, timeout=120):
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False,
                cwd=PROJECT_ROOT,
            )
        except FileNotFoundError as exc:
            raise RuntimeError(
                "Docker CLI is not installed or not in PATH."
            ) from exc
        except subprocess.TimeoutExpired as exc:
            raise RuntimeError("Docker Compose command timed out.") from exc

        if result.returncode != 0:
            raise RuntimeError(
                result.stderr.strip()
                or result.stdout.strip()
                or "Docker Compose operation failed."
            )

        return result.stdout.strip()

    def ensure_docker_running(self):
        self._run(["docker", "info"])
        self._run(["docker", "compose", "version"])

        if not COMPOSE_FILE.is_file():
            raise RuntimeError(f"Floci Compose file not found: {COMPOSE_FILE}")

    def start(self):
        self.ensure_docker_running()
        print(colorize("Starting Floci...", "yellow"))
        self._run(self.compose + ["up", "--detach", "floci"], timeout=600)
        print(colorize("Floci container started.", "green"))

    def stop(self):
        self.ensure_docker_running()
        self._run(self.compose + ["stop", "floci"])
        print(colorize("Floci container stopped.", "green"))

    def status(self):
        self.ensure_docker_running()
        result = self._run(self.compose + ["ps", "--all"])
        if result:
            print(result)
        else:
            print(colorize("Floci: NOT CREATED", "red"))

    def logs(self):
        self.ensure_docker_running()
        result = self._run(self.compose + ["logs", "--tail", "100", "floci"])
        if result:
            print(result)
        else:
            print("No Floci logs available.")

    def remove(self):
        self.ensure_docker_running()
        self._run(self.compose + ["rm", "--stop", "--force", "floci"])
        print("Floci container removed. Persistent data was kept.")
