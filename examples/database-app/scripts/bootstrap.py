"""azd hook: initialize SQL using the deployer's Azure CLI session and Docker."""

import json
import os
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "web"))
from sql_errors import extract_sql_error_summary


def run(args, **kwargs):
    return subprocess.run(args, check=True, text=True, capture_output=True, **kwargs).stdout


def main():
    az = shutil.which("az")
    if not az:
        raise RuntimeError("Install Azure CLI and sign in before provisioning")
    required = ("AZURE_SUBSCRIPTION_ID", "SQL_SERVER", "SQL_DATABASE", "WEB_IDENTITY_CLIENT_ID")
    if any(not os.environ.get(name) for name in required):
        raise RuntimeError("Provision resources first; required azd outputs are missing")

    suffix = uuid.uuid4().hex[:12]
    image = f"database-app-bootstrap:{suffix}"
    container = f"database-app-bootstrap-{suffix}"
    try:
        print("Building the bootstrap container (no local ODBC installation required)", flush=True)
        subprocess.run(
            ["docker", "build", "--platform", "linux/amd64", "-t", image, str(ROOT / "src" / "web")],
            check=True,
        )
        for attempt in range(6):
            token = run([
                az, "account", "get-access-token", "--subscription", os.environ["AZURE_SUBSCRIPTION_ID"],
                "--resource", "https://database.windows.net/", "--query", "accessToken", "-o", "tsv",
            ]).strip()
            try:
                run([
                    "docker", "run", "--rm", "-i", "--platform", "linux/amd64", "--name", container,
                    "-e", "SQL_SERVER", "-e", "SQL_DATABASE", image, "python", "bootstrap.py",
                ], input=json.dumps({
                    "access_token": token,
                    "client_id": os.environ["WEB_IDENTITY_CLIENT_ID"],
                }), timeout=180)
                print("SQL schema, sample data, and read-only managed identity are ready")
                return
            except subprocess.CalledProcessError as error:
                if attempt == 5:
                    summary = extract_sql_error_summary(error.stderr)
                    raise RuntimeError(
                        f"SQL bootstrap failed. {summary + '. ' if summary else ''}"
                        "Check SQL_CLIENT_IP, the Azure CLI account's "
                        "Entra admin membership, and SQL readiness. Then rerun azd hooks run postprovision."
                    ) from None
                time.sleep(10)
    finally:
        subprocess.run(["docker", "rm", "-f", container], capture_output=True)
        subprocess.run(["docker", "image", "rm", image], capture_output=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        # Never print subprocess stderr: identity/driver messages may contain private values.
        print(str(error) if isinstance(error, RuntimeError) else "Bootstrap failed; check Docker and Azure CLI setup",
              file=sys.stderr)
        sys.exit(1)
