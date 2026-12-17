import os
import requests
from rich import print as rprint

URL = os.environ["NAUTOBOT_URL"].rstrip("/") + "/api/dcim/devices/"

headers = {"Authorization": "Token " + os.environ["NAUTOBOT_TOKEN"]}

response = requests.get(URL, headers=headers)
rprint(response)
rprint(response.json())
