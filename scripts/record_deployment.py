import csv
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

archivo = Path("datos/despliegues.csv")
archivo.parent.mkdir(parents=True, exist_ok=True)

sha = os.getenv("GITHUB_SHA", "")
commit_fecha = subprocess.check_output(
    ["git", "show", "-s", "--format=%cI", sha],
    text=True
).strip()

despliegue_fecha = datetime.now(timezone.utc).isoformat()
commit_dt = datetime.fromisoformat(commit_fecha.replace("Z", "+00:00"))
despliegue_dt = datetime.now(timezone.utc)
lead_time = int((despliegue_dt - commit_dt).total_seconds())

registro = {
    "fecha_despliegue_utc": despliegue_fecha,
    "fecha_commit_utc": commit_fecha,
    "lead_time_segundos": lead_time,
    "commit_sha": sha,
    "run_id": os.getenv("GITHUB_RUN_ID", ""),
    "run_number": os.getenv("GITHUB_RUN_NUMBER", ""),
    "run_url": (
        f'{os.getenv("GITHUB_SERVER_URL", "")}/'
        f'{os.getenv("GITHUB_REPOSITORY", "")}/actions/runs/'
        f'{os.getenv("GITHUB_RUN_ID", "")}'
    ),
    "resultado": os.getenv("DEPLOY_RESULTADO", "success"),
}

campos = list(registro.keys())
nuevo = not archivo.exists()

with archivo.open("a", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=campos)
    if nuevo:
        writer.writeheader()
    writer.writerow(registro)

print(f"Registro DORA guardado: {archivo}")
print(registro)
