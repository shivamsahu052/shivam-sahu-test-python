import json

from urllib.request import urlopen


api_url = "https://jsonplaceholder.typicode.com/users"

try:
    response = urlopen(api_url, timeout=10)

    if response.status == 200:
        data = json.loads(response.read().decode("utf-8"))

        for user in data:
            print("Name:", user["name"])
            print("Email:", user["email"])
            print("Phone:", user["phone"])
            print()

        with open("users.json", "w") as file:
            json.dump(data, file, indent=4)

        print("Total number of users fetched:", len(data))
    else:
        print("Error: Status code is", response.status)


except TimeoutError:
    print("Error: Request timed out")
except json.JSONDecodeError:
    print("Error: Could not read JSON data")
except Exception as e:
    print("Error:", e)
