from datetime import datetime
import os

import requests

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def generate_log(data):
    """Write each item in data to a dated log file and return the filename."""
    # STEP 1: Validate input
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    # STEP 2: Generate a filename with today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # STEP 3: Write the log entries to the file
    with open(filename, "w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # STEP 4: Print a confirmation message
    print(f"Log written to {filename}")
    return filename


def fetch_data(url=API_URL):
    """Fetch one post from the API. Return {} if the request fails."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print(f"Request failed: {error}")
        return {}


if __name__ == "__main__":
    log_data = ["User logged in", "User updated profile", "Report exported"]

    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)
    log_data.append(f"Fetched post title: {title}")

    generate_log(log_data)