import requests
import pandas as pd
import json

def extract_comments():
    with open("data/last_loaded.json") as f:
        last_loaded_id = json.load(f)["last_loaded_id"]

    all_new_data = []
    page = 1
    limit = 50

    while True:
        url = "https://jsonplaceholder.typicode.com/comments"
        params = {"_page": page, "_limit": limit}

        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()
        if not data:
            break

        df_page = pd.DataFrame(data)
        df_page = df_page[df_page["id"] > last_loaded_id]

        if not df_page.empty:
            all_new_data.append(df_page)

        page += 1

    if all_new_data:
        return pd.concat(all_new_data, ignore_index=True)
    else:
        return pd.DataFrame()
