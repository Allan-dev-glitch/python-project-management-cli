import json
import os

FILE = "data.json"

def save_data(users):
    data = [user.to_dict() for user in users]

    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


def load_data():
    if not os.path.exists(FILE):
        return []

    try:
        with open(FILE) as f:
            return json.load(f)
    except:
        return []