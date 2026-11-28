
import argparse
import shlex
RED = "\033[91m"
RESET = "\033[0m"
from .terminal import colorize
from .docker_manager import DockerManager
from .health_check import wait_until_healthy
from .config import (
    HOST,
    PORT,
    AWS_PORT_DIR,
)


def configure_environment():

    commands = [
        "unset AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY "
        "AWS_SESSION_TOKEN AWS_PROFILE",

        f"export AWS_ENDPOINT_URL=https://{HOST}:{PORT}",

        f"export AWS_SHARED_CREDENTIALS_FILE="
        f"{shlex.quote(str(AWS_PORT_DIR / 'emulator_credentials'))}",

        f"export AWS_CONFIG_FILE="
        f"{shlex.quote(str(AWS_PORT_DIR / 'config'))}",

        f"export AWS_CA_BUNDLE="
        f"{shlex.quote(str(AWS_PORT_DIR / 'ca.pem'))}",

        "export AWS_EC2_METADATA_DISABLED=true",
        "export AWS_DISABLE_HOST_PREFIX_INJECTION=true",
        "export AWS_REGION=us-east-1",
        "export AWS_DEFAULT_REGION=us-east-1",
    ]

    print("\n".join(commands))


def main():

    parser = argparse.ArgumentParser(
        description="AWS Local Environment Manager"
    )

    parser.add_argument(
        "command",
        choices=[
            "build",
            "start",
            "stop",
            "status",
            "logs",
            "remove",
            "env"
        ]
    )

    args = parser.parse_args()

    docker = DockerManager()

    try:

        if args.command == "build":
            docker.build_image()

        elif args.command == "start":
            docker.start()
            wait_until_healthy()

        elif args.command == "stop":
            docker.stop()

        elif args.command == "status":
            docker.status()

        elif args.command == "logs":
            docker.logs()

        elif args.command == "remove":
            docker.remove()

        elif args.command == "env":
            configure_environment()

    except (RuntimeError, TimeoutError) as error:
        parser.exit(1, f"\n{RED}ERROR: {error}{RESET}\n")


if __name__ == "__main__":
    main()
