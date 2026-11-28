from pathlib import Path

# Project configuration
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Docker configuration
IMAGE_NAME = "aws-emulator"
CONTAINER_NAME = "aws-emulator-local"

CONTAINER_LABEL = "local.aws-emulator.managed"
CONTAINER_LABEL_VALUE = "python-manager"

# Emulator configuration
HOST = "127.0.0.1"
PORT = 9297
MEMORY_LIMIT = "2g"

# Local AWS configuration
AWS_HOME = Path.home() / ".aws" / "emulator"
AWS_PORT_DIR = AWS_HOME / str(PORT)

HEALTH_URL = f"https://{HOST}:{PORT}/__admin/health"
CA_FILE = AWS_PORT_DIR / "ca.pem"

STARTUP_TIMEOUT = 60
