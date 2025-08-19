import requests
import time
import json
import random

# URL of your local server
SERVER_URL = "http://192.168.1.6:5000"

# Fallback quotes in case server is unreachable
fallback_quotes = [
    {"quote": "Believe in yourself!", "author": "Unknown"},
    {"quote": "Success is the sum of small efforts.", "author": "Robert Collier"},
    {"quote": "Don’t wait. The time will never be just right.", "author": "Napoleon Hill"},
    {"quote": "Every day is a new opportunity to grow.", "author": "Unknown"},
    {"quote": "Small steps lead to big changes.", "author": "Unknown"}
    {"quote": "written by aswathy.", "author": "aswathy"}
    {"quote": "written by sreejith.", "author": "sreejith"}

]

def fetch_quote():
    try:
        response = requests.get(f"{SERVER_URL}/quote/", timeout=5)  # 5s timeout
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        # print("Error fetching quote from server:", e)
        # Use a random fallback quote
        fallback = random.choice(fallback_quotes)
        return {
            "status": 200,
            "message": "Fallback quote used",
            "data": {
                "quote": fallback["quote"],
                "author": fallback["author"],
                "source": "fallback"
            }
        }
    
def dummy():
    pass


def main():
    while True:
        quote_data = fetch_quote()
        if quote_data:
            print(quote_data['data']['quote'])
        # Wait 10 seconds for testing (later we can make it 1 hour)
        time.sleep(50)

if __name__ == "__main__":
    main()
