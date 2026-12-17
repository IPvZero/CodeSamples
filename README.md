# CodeSamples | Network automation lessons

These are the examples I used to teach network engineers how to automate everyday tasks. Each folder goes with a different set of lessons. Start with the topic you’re studying and open the script alongside the recording.

**New to Python?** Try [hello.py](Intro_Python_Net_Eng/hello.py), then explore [dictionaries](Intro_Python_Net_Eng/dictionaries/) and [control flow](Intro_Python_Net_Eng/control-flow/). Those skills come together when you turn a device response into a list of interfaces or decide which neighbours need attention.

## Find your lesson

| Folder | What you’ll find |
| --- | --- |
| [Intro to Python for network engineers](Intro_Python_Net_Eng/) | Functions, classes, concurrency, templates and REST requests |
| [Structured data](Structured_Data/) | Four Nornir runbooks for working with device output. The fourth uses CDP neighbours to build and send configuration commands. |
| [Ansible](Ansible/) | Playbooks for VLANs, OSPF, BGP, backups and multivendor networks |
| [Advanced network automation](ADV-NET/) | Configuration management, reachability checks, duplicate detection, CI/CD and telemetry |
| [Juniper automation](Juniper-Automation/) | Configuration generation, Batfish, Nautobot REST and GraphQL queries, and Jenkins pipelines |
| [ENSLD](ENSLD/) | REST and NETCONF examples, including reading and configuring ACLs |
| [SPCOR](SPCOR/example1.py) | Request an API token and use it to create a network |
| [Linux+](Linux%2B/) | Install Nginx with Ansible and explore a Linode deployment with Terraform |

## Before you run a lesson

These examples follow the course recordings. Some are partial exercises, and package versions or API endpoints may have changed since recording. Check the imports, inventory and relative paths in the lesson folder. There is no single setup for the whole repository.

Use an isolated lab. Read each script before running or importing it. Some examples write device configurations, create API records or provision billable resources. Replace sample addresses and credentials with your own lab settings. Older examples may disable peer verification or include lab passwords. Keep verification enabled and use a trusted certificate when adapting them.

## Credentials for selected lessons

The following examples now take credentials separately from the code. If the recording shows a literal value, use the corresponding setting below. Keep local secrets out of Git.

| Lesson | Setup |
| --- | --- |
| [GoREST POST](Intro_Python_Net_Eng/rest/post_example.py) | Set `GOREST_TOKEN` to the token alone. The script adds the Bearer prefix and submits a new user record. Use unique test data. |
| [Nautobot](Juniper-Automation/Nautobot-Example/) | Set `NAUTOBOT_URL` to your HTTPS lab base URL without `/api` and `NAUTOBOT_TOKEN` to the raw token. For a private CA, set `REQUESTS_CA_BUNDLE` to the CA certificate file. Start with script1.py. Script2.py creates a device and requires IDs from your own lab. |
| [Jenkins](Juniper-Automation/Jenkins/) | Store the Slack token as a Jenkins Secret text credential with ID `slack-token`. Configure the Slack plugin and choose a lab channel before running either pipeline. |
| [Linux+ Ansible](Linux%2B/Ansible/) | Replace the three documentation addresses and the SSH user in a local inventory copy. From the lesson directory, run `ansible-playbook -i /path/to/local-inventory playbook1.yml --ask-pass --ask-become-pass` for password authentication. With SSH keys, omit `--ask-pass`. |

For more walkthroughs, visit [IPvZero on YouTube](https://www.youtube.com/@IPvZero) or browse the [video and script index](https://github.com/IPvZero/IPvZero).
