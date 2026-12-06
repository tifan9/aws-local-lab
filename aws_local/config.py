from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
COMPOSE_FILE = PROJECT_ROOT / "floci" / "data" / "compose.yaml"
HOST = "127.0.0.1"
PORT = 4566
HEALTH_URL = f"http://{HOST}:{PORT}/health"

STARTUP_TIMEOUT = 60
