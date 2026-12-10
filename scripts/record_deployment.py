import csv
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

archivo = Path("datos/despliegues.csv")
archivo.parent.mkdir(parents=True, exist_ok=True)

sha = os.environ["GITHUB_SHA"]

commit_at = subprocess.check_output(
    ["git", "show", "-s", "--format=%cI", sha],
    text=True
).strip()

deployed_at = datetime.now(timezone.utc).isoformat()

registro = {
    "run_id": os.getenv("GITHUB_RUN_ID", ""),
    "sha": sha,
    "commit_at": commit_at,
    "deployed_at": deployed_at,
    "failed": "0",
    "recovery_of": "",
    "run_url": (
        f'{os.getenv("GITHUB_SERVER_URL", "")}/'
        f'{os.getenv("GITHUB_REPOSITORY", "")}/actions/runs/'
        f'{os.getenv("GITHUB_RUN_ID", "")}'
    ),
}

campos = [
    "run_id",
    "sha",
    "commit_at",
    "deployed_at",
    "failed",
    "recovery_of",
    "run_url",
]

nuevo = not archivo.exists()

with archivo.open("a", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=campos)
    if nuevo:
        writer.writeheader()
    writer.writerow(registro)

print(f"Registro DORA guardado: {archivo}")
print(registro)
