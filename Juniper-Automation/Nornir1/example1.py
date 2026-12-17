from nornir import InitNornir

nr = InitNornir(config_file="config.yaml")
print("Password configured:", bool(nr.inventory.hosts["R3"].password))
