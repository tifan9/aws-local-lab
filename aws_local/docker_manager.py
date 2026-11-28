import json
import subprocess
from .terminal import colorize
from .config import (
    PROJECT_ROOT,
    IMAGE_NAME,
    CONTAINER_NAME,
    CONTAINER_LABEL,
    CONTAINER_LABEL_VALUE,
    HOST,
    PORT,
    MEMORY_LIMIT,
    AWS_HOME,
)


class DockerManager:

    def _run(self, command, timeout=120):
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False
            )

        except FileNotFoundError as exc:
            raise RuntimeError(
                "Docker CLI is not installed or not in PATH."
            ) from exc

        except subprocess.TimeoutExpired as exc:
            raise RuntimeError(
                "Docker command timed out."
            ) from exc

        if result.returncode != 0:
            raise RuntimeError(
                result.stderr.strip() or
                "Docker operation failed."
            )

        return result.stdout.strip()

    def ensure_docker_running(self):
        self._run(["docker", "info"])

    def build_image(self):
        self.ensure_docker_running()

        dockerfile = PROJECT_ROOT / "Dockerfile"

        if not dockerfile.exists():
            raise RuntimeError("Dockerfile not found.")

        print(colorize("Building AWS Emulator image...", "yellow"))
        print(colorize("This may take a few moments...", "yellow"))

        self._run(
            [
                "docker", "build",
                "--platform", "linux/amd64",
                "-t", IMAGE_NAME,
                str(PROJECT_ROOT)
            ],
            timeout=600
        )

        print(colorize("AWS Emulator image built successfully.", "green"))

    def _inspect_container(self):
        result = subprocess.run(
            ["docker", "container", "inspect", CONTAINER_NAME],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:
            if (
                "No such object" in result.stderr
                or "No such container" in result.stderr
            ):
                return None

            raise RuntimeError(
                result.stderr.strip() or "Failed to inspect container."
            )

        return json.loads(result.stdout)[0]

    def _validate_container(self, container):

        labels = (container.get("Config", {}).get("Labels") or {})

        if labels.get(CONTAINER_LABEL) != CONTAINER_LABEL_VALUE:
            raise RuntimeError("Container name already belongs to "
                "another application. Refusing to modify it.")

    def _image_exists(self):
        result = subprocess.run(
            ["docker", "image", "inspect", IMAGE_NAME],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            return True

        if "No such image" in result.stderr:
            return False

        raise RuntimeError(
            result.stderr.strip() or "Failed to inspect Docker image."
        )

    def start(self):

        self.ensure_docker_running()

        # Ensure the host directory exists
        AWS_HOME.mkdir(parents=True, exist_ok=True)

        # Check whether the container already exists
        container = self._inspect_container()

        if container:

            self._validate_container(container)

            # Avoid restarting an already running container
            if container["State"]["Running"]:
                print(colorize("AWS Emulator container is already running.", "green"))
                return

            # Reuse the existing stopped container
            print(colorize("Starting existing AWS Emulator container...", "yellow"))

            self._run([
                "docker", "start", CONTAINER_NAME
            ])

        else:

            # Check whether the image exists
            if not self._image_exists():

                print(colorize("AWS Emulator image not found.", "red"))
                print(colorize("Building the image now...", "yellow"))

                self.build_image()

            print(colorize("Creating and starting AWS Emulator container...", "yellow"))

            self._run([
                "docker", "run",
                "-d",
                "--name", CONTAINER_NAME,
                "--label",
                f"{CONTAINER_LABEL}={CONTAINER_LABEL_VALUE}",
                "--memory", MEMORY_LIMIT,
                "--memory-swap", MEMORY_LIMIT,
                "--publish",
                f"{HOST}:{PORT}:{PORT}",
                "--env", "HOME=/home/emulator",
                "--volume",
                f"{AWS_HOME}:/home/emulator/.aws/emulator",
                IMAGE_NAME,
                "-p", str(PORT)
            ])

        print(colorize("AWS Emulator container started successfully.", "green"))

    def stop(self):

        self.ensure_docker_running()

        container = self._inspect_container()

        if not container:
            print(colorize("Container does not exist.", "yellow"))
            return

        self._validate_container(container)

        if not container["State"]["Running"]:
            print(colorize("Container is already stopped.", "yellow"))
            return

        self._run([
            "docker", "stop", CONTAINER_NAME
        ])

        print(colorize("Container stopped.", "green"))

    def status(self):

        self.ensure_docker_running()

        container = self._inspect_container()

        if not container:
            print(colorize("AWS Emulator: NOT CREATED", "red"))
            return

        self._validate_container(container)

        state = container["State"]["Status"]
        color = "green" if state == "running" else "yellow"

        print(colorize(f"AWS Emulator: {state.upper()}", color))

    def logs(self):

        self.ensure_docker_running()

        container = self._inspect_container()

        if not container:
            print("No container found.")
            return

        self._validate_container(container)

        subprocess.run([
            "docker", "logs",
            "--tail", "100",
            CONTAINER_NAME
        ])

    def remove(self):

        self.ensure_docker_running()

        container = self._inspect_container()

        if not container:
            print("Container does not exist.")
            return

        self._validate_container(container)

        self._run([
            "docker", "rm", "-f", CONTAINER_NAME
        ])

        print("Container removed.")
