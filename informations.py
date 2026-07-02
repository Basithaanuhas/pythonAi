import requests
from custom_output import *
from internet import no_internet
from connections import has_internet
from javis import speek
def wiki(search):
    if has_internet():
        try:

            url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{search}"

            headers = {
                "User-Agent": "MyAIProject/1.0"
            }

            r = requests.get(url, headers=headers)

            if r.status_code == 200:

                data = r.json()

                return data["extract"]
                speek(data["extract"])

            else:
                print(Error("SYSTEM Error:", r.status_code))
                speek("A system error occurred while fetching the Wikipedia summary.")

        except Exception as e:
            print(Error("SYSTEM Error:", e))
            speek("An error occurred while fetching the Wikipedia summary.")
    else:
        no_internet()