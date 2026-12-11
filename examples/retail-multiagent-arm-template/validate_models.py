"""Read-only lifecycle, SKU, and quota checks before retail resource creation."""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def azure_json(arguments, subscription):
    command = [shutil.which("az") or "az", *arguments, "--output", "json", "--only-show-errors"]
    if subscription:
        command.extend(["--subscription", subscription])
    result = subprocess.run(command, capture_output=True, text=True, check=False, timeout=120)
    if result.returncode:
        raise RuntimeError("Azure catalog/quota lookup failed; check sign-in, subscription, and network access")
    return json.loads(result.stdout)


def check_model(catalog, usage, name, version, sku, capacity):
    match = next((
        entry["model"] for entry in catalog
        if entry.get("model", {}).get("name") == name
        and entry["model"].get("version") == version
        and entry["model"].get("lifecycleStatus") == "GenerallyAvailable"
        and any(option.get("name") == sku for option in entry["model"].get("skus", []))
    ), None)
    if match is None:
        raise ValueError(f"{name} {version}: no generally available {sku} deployment in this region")
    quota_name = f"OpenAI.{sku}.{name}".lower()
    quota = next((
        entry for entry in usage
        if entry.get("name", {}).get("value", "").lower() == quota_name
    ), None)
    if quota is None:
        raise ValueError(f"{name}: matching {sku} quota is unknown; do not assume unlimited capacity")
    available = quota["limit"] - quota["currentValue"]
    if capacity > available:
        raise ValueError(f"{name}: requested {capacity} capacity units but only {available:g} are available")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--location", required=True)
    parser.add_argument("--subscription")
    parser.add_argument("--mode", choices=("minimal", "standard", "premium"), default="standard")
    parser.add_argument("--no-multi-region", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    template = json.loads((root / "azuredeploy.json").read_text(encoding="utf-8"))
    parameters = json.loads((root / "azuredeploy.parameters.json").read_text(encoding="utf-8"))["parameters"]
    models = template["variables"]["modelDeployments"]
    mode = ("minimal", "standard", "premium").index(args.mode)
    targets = [
        ("chatModel", args.location, "GlobalStandard", (10, 20, 40)[mode]),
        ("graderModel", parameters.get("graderLocation", {}).get("value", args.location),
         "GlobalStandard", (5, 15, 30)[mode]),
    ]
    if not args.no_multi_region:
        targets.extend([
            ("chatModelMini", parameters.get("secondaryLocation", {}).get("value", "westus3"),
             "GlobalStandard", (10, 15, 30)[mode]),
            ("embeddingModel", parameters.get("tertiaryLocation", {}).get("value", "francecentral"),
             "GlobalStandard", (20, 30, 60)[mode]),
        ])
    region_data = {}
    requested = {}
    try:
        for key, region, sku, capacity in targets:
            if region not in region_data:
                region_data[region] = (
                    azure_json(["cognitiveservices", "model", "list", "--location", region], args.subscription),
                    azure_json(["cognitiveservices", "usage", "list", "--location", region], args.subscription),
                )
            model = models[key]
            bucket = (region, sku, model["name"])
            requested[bucket] = requested.get(bucket, 0) + capacity
            check_model(*region_data[region], model["name"], model["version"], sku, requested[bucket])
            print(f"Checked {key}: {model['name']} {model['version']}, {region}, {sku}")
    except (ValueError, RuntimeError, OSError, subprocess.TimeoutExpired) as error:
        print(f"Model preflight failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
