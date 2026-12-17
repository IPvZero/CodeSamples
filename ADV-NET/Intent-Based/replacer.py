import argparse
from pathlib import Path
from nornir import InitNornir

from nornir_utils.plugins.tasks.data import load_yaml
from nornir_jinja2.plugins.tasks import template_file
from nornir_napalm.plugins.tasks import napalm_configure


def load_vars(task):
    data = task.run(task=load_yaml, file=f"./host_vars/{task.host}.yaml")
    task.host["facts"] = data.result


def replace_config(task):
    template_results = task.run(
        task=template_file, template=f"{task.host}.j2", path="./templates"
    )
    task.host["base_config"] = template_results.result
    configuration = task.host["base_config"]
    task.run(task=napalm_configure, configuration=configuration, replace=True)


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
        if nr.run(task=load_vars).failed:
            raise SystemExit("Missing host data. No replacement attempted.")
        results = nr.run(task=replace_config)
        if results.failed:
            raise SystemExit(
                "Replacement failed on: " + ", ".join(results.failed_hosts)
            )
        print("Commands sent. Verify each device before saving.")


if __name__ == "__main__":
    main()
