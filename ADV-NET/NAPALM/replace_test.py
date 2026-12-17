import argparse
from pathlib import Path
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_configure


def replace_stuff(task):
    task.run(
        task=napalm_configure,
        filename=f"backup-directory/{task.host}.txt",
        replace=True,
    )


def main():
    parser = argparse.ArgumentParser(
        description="Replace running configurations in an isolated lab."
    )
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if Path.cwd() != Path(__file__).resolve().parent:
        parser.error("Run from the lesson folder")
    with InitNornir(config_file="config.yaml") as nr:
        names = sorted(nr.inventory.hosts)
        print("Full configuration replacement targets:", ", ".join(names))
        if not names or not args.apply:
            return
        if input("Type REPLACE to overwrite all listed devices: ") != "REPLACE":
            return
        results = nr.run(task=replace_stuff)
        if results.failed:
            raise SystemExit(
                "Replacement failed on: " + ", ".join(results.failed_hosts)
            )
        print("Commands sent. Verify each device before saving.")


if __name__ == "__main__":
    main()
