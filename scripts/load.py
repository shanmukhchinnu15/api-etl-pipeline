import sqlite3
import json

def load_to_db(df):
    if df.empty:
        print("No new data to load")
        return

    conn = sqlite3.connect("database.db")
    df.to_sql("comments_fact", conn, if_exists="append", index=False)

    last_loaded_id = df["id"].max()
    with open("data/last_loaded.json", "w") as f:
        json.dump({"last_loaded_id": int(last_loaded_id)}, f)

    conn.close()
