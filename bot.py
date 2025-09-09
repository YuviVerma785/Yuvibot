import requests

def lock_group_name(group_id, access_token):
    url = f"https://graph.facebook.com/v13.0/{group_id}"
    params = {
        "name": "LOCKED",
        "access_token": access_token
    }
    response = requests.post(url, params=params)
    if response.status_code == 200:
        print("Group name locked!")
    else:
        print("Failed to lock group name!")
        print(response.text)

group_id = "1089600856634158"
access_token = "EAAD6V7os0gcBPXUafOrm6dZBvimport requests