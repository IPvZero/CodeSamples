import os
import requests
from rich import print as rprint

query = """
query {
  devices {
    id
    name
    interfaces {
      name
      ip_addresses {
        address
      }
    }
  }
}
"""
payload = {"query": query}

URL = os.environ["NAUTOBOT_URL"].rstrip("/") + "/api/graphql/"
headers = {
    "Authorization": "Token " + os.environ["NAUTOBOT_TOKEN"],
    "Content-Type": "application/json",
}

response = requests.post(URL, headers=headers, json=payload)
rprint(response.status_code)
dict_response = response.json()
devices = dict_response["data"]["devices"]
for device in devices:
    rprint(device)
