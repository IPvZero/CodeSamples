# Changes from the recordings

Use an isolated lab. Check credentials, target addresses and backups before connecting. These changes cover selected lessons only.

- **ADV-NET / Intent-Based** — Run update_golden.sh from the lesson directory only when establishing a trusted baseline. The read-only network-tester.py expects one nonempty JSON object per device and feature, in files such as ospf_iosxe_R1_ops.txt and config_iosxe_R1_running-config.json. Unsupported layouts or collection failures yield status 1 (unknown). Exact snapshot equality yields 0. Differences yield 2 after a successful pyATS diff. Operational counters can change between runs. Inspect the new review directory before deciding whether configuration changes are needed. Protect the snapshots and remove them locally when finished.
- **Configuration replacement** — Security/runbook4.py, NAPALM/feature.py, NAPALM/replace_test.py and Intent-Based/replacer.py list targets by default. Run from the lesson folder. Only use --apply and type REPLACE if you intend to overwrite running configurations across the listed inventory. Verify all devices afterwards. There is no automatic undo.
- **Flask** — Start the examples directly with Python. Both listen on localhost with debugging off. The ADV-NET Flask device routes require LAB_VIEW_TOKEN in the server environment and a matching Authorization bearer header from the client. Use a separate random lab token. Do not expose these examples externally.
- **Linux ping** — script4.py accepts IPv4 subnets with at most 256 addresses and runs at most eight processes at a time.
- **Console output** — Password examples report whether a password is configured. Other lessons can still print device configurations. Keep terminal recordings and logs private.
