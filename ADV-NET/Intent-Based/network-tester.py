"""Compare lab snapshots. Run replacer.py separately after reviewing drift."""

import json
from pathlib import Path
import subprocess
import tempfile

import yaml


def snapshots(folder, devices):
    files = {}
    if not devices:
        raise ValueError("No expected devices")
    for device in devices:
        for feature in ("config", "ospf"):
            matches = [
                p
                for p in folder.glob(f"{feature}_*")
                if f"_{device}_" in p.name and p.suffix in {".txt", ".json"}
            ]
            if len(matches) != 1:
                raise ValueError(f"Expected one {feature} snapshot for {device}")
            path = matches[0]
            value = json.loads(path.read_text())
            if not isinstance(value, dict) or not value:
                raise ValueError(f"Empty or invalid snapshot: {path.name}")
            files[path.name] = value
    return files


def check(root, devices):
    baseline = root / "golden-config"
    expected = snapshots(baseline, devices)
    run = Path(tempfile.mkdtemp(prefix="review-", dir=root))
    current = run / "current-config"
    print("Review directory:", run)
    subprocess.run(
        [
            "pyats",
            "learn",
            "ospf",
            "config",
            "--testbed-file",
            str(root / "testbed.yaml"),
            "--output",
            str(current),
        ],
        check=True,
    )
    actual = snapshots(current, devices)
    if actual.keys() != expected.keys():
        raise ValueError("Snapshot names changed")
    if actual == expected:
        return 0
    subprocess.run(
        [
            "pyats",
            "diff",
            str(baseline),
            str(current),
            "--output",
            str(run / "configs-diff"),
        ],
        check=True,
    )
    return 2


def main():
    root = Path(__file__).resolve().parent
    try:
        devices = yaml.safe_load((root / "testbed.yaml").read_text())["devices"]
        hosts = yaml.safe_load((root / "hosts.yaml").read_text())
        if not isinstance(devices, dict) or set(devices) != set(hosts):
            raise ValueError("Inventory and testbed must agree")
        status = check(root, devices)
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        subprocess.CalledProcessError,
        yaml.YAMLError,
    ) as error:
        print(
            f"Unknown state ({type(error).__name__}). Check the baseline and collection output."
        )
        return 1
    print(
        "Snapshots match."
        if status == 0
        else "Snapshot differences detected. Review the artefacts before remediation."
    )
    return status


if __name__ == "__main__":
    raise SystemExit(main())
