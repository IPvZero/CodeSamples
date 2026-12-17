from nornir import InitNornir
from nornir_scrapli.tasks import send_command
from nornir_utils.plugins.functions import print_result


command_list = ["show ip interface brief", "show version", "show run"]


def show_command_test(task):
    for cmd in command_list:
        task.run(task=send_command, command=cmd)


if __name__ == "__main__":
    with InitNornir(config_file="config.yaml") as nr:
        print_result(nr.run(task=show_command_test))
