import os
import requests

query = """
query {
  devices {
    name
  }
}
"""
payload = {"query": query}

url = os.environ["NAUTOBOT_URL"].rstrip("/") + "/api/graphql/"

headers = {
    "Authorization": "Token " + os.environ["NAUTOBOT_TOKEN"],
    "Content-Type": "application/json",
}

response = requests.post(url, headers=headers, json=payload)

print(response.status_code)
print(response.json())
