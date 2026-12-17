import os
import json
import httpx
from rich import print as rprint

headers = {
    "Authorization": "Bearer " + os.environ["GOREST_TOKEN"],
}
my_url = "https://gorest.co.in/public/v1/users"

payload = {
    "name": "Trevor Sullivan",
    "gender": "male",
    "email": "trevorsullivan17823872@15ce.com",
    "status": "active",
}


def post_stuff(url):
    with httpx.Client() as client:
        response = client.post(url, headers=headers, data=payload)
        structured_response = json.loads(response.text)
        return response, structured_response


results = post_stuff(url=my_url)
rprint(results)
