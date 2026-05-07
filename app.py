from flask import Flask
import os
from datetime import datetime

app = Flask(__name__)

DATA_DIR = "/app/data"

@app.route("/")
def create_files():

    os.makedirs(DATA_DIR, exist_ok=True)

    for i in range(1,11):
        file_path = f"{DATA_DIR}/subor_{i}.txt"

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(f"Textovy subor cislo {i}\n")
            file.write(f"Vytvorene: {datetime.now()}\n")

    return "Bolo vytvorenych 10 suborov."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)