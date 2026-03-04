import requests
import time
import csv
import os
from datetime import datetime

API_URL = "https://catfact.ninja/fact"

def test_api():
    start = time.time()

    try:
        response = requests.get(API_URL, timeout=10)
        status = response.status_code
        success = status == 200
    except Exception:
        status = "ERROR"
        success = False

    end = time.time()
    response_time = round(end - start, 3)

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": status,
        "response_time": response_time,
        "success": success
    }

def save_result(result):
    file_exists = os.path.isfile("results.csv")

    with open("results.csv", "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=result.keys())

        if not file_exists:
            writer.writeheader()

        writer.writerow(result)

if __name__ == "__main__":
    result = test_api()
    save_result(result)
