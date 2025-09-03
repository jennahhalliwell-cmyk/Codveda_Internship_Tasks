# API Integration - Cat Facts
# Codveda Internship - Level 2 Task 3
# Author: Jenna Halliwell

import requests

def get_cat_fact():
    try:
        url = "https://catfact.ninja/fact"
        response = requests.get(url)

        # check if request was successful
        if response.status_code != 200:
            print("Error: Unable to fetch cat fact. Please try again later.")
            return

        data = response.json()
        fact = data.get("fact", "No fact found.")
        print("🐱 Cat Fact:", fact)

    except requests.exceptions.RequestException as e:
        print("Network error:", e)
    except Exception as e:
        print("An unexpected error occurred:", e)

if __name__ == "__main__":
    get_cat_fact()
