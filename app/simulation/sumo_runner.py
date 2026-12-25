import os
import subprocess
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

SUMO_HOME = os.environ.get("SUMO_HOME")

if not SUMO_HOME:
    raise RuntimeError(
        "SUMO_HOME environment variable is not set."
    )


SUMO_BINARY = Path(SUMO_HOME) / "bin" / "sumo.exe"


def run_simulation(config_file: str):
    """
    Run a SUMO simulation using an existing .sumocfg file.
    """

    config_path = PROJECT_ROOT / config_file

    if not config_path.exists():
        raise FileNotFoundError(
            f"SUMO configuration not found: {config_path}"
        )

    if not SUMO_BINARY.exists():
        raise FileNotFoundError(
            f"SUMO executable not found: {SUMO_BINARY}"
        )

    command = [
        str(SUMO_BINARY),
        "-c",
        str(config_path)
    ]

    result = subprocess.run(
        command,
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True
    )

    return {
        "return_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "success": result.returncode == 0
    }