
import argparse

RED = "\033[91m"
RESET = "\033[0m"
from .docker_manager import DockerManager
from .health_check import wait_until_healthy
from .config import HOST, PORT


def configure_environment():
    commands = [
        "unset AWS_SESSION_TOKEN AWS_PROFILE AWS_SHARED_CREDENTIALS_FILE "
        "AWS_CONFIG_FILE AWS_CA_BUNDLE",
        f"export AWS_ENDPOINT_URL=http://{HOST}:{PORT}",
        "export AWS_ACCESS_KEY_ID=test",
        "export AWS_SECRET_ACCESS_KEY=test",
        "export AWS_EC2_METADATA_DISABLED=true",
        "export AWS_REGION=us-east-1",
        "export AWS_DEFAULT_REGION=us-east-1",
    ]
    print("\n".join(commands))


def main():
    parser = argparse.ArgumentParser(
        description="Floci local AWS environment manager"
    )
    parser.add_argument(
        "command",
        choices=[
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
        if args.command == "start":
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
