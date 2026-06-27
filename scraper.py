# scraper.py
# -------------------------------------------------------------
# This file fetches game deals and saves them into a CSV file.
# We use the CheapShark API (free, legal, no key needed).
# -------------------------------------------------------------

import requests          # Used to download data from the internet
import pandas as pd      # Used to organize data and save as CSV


def fetch_deals():
    """Fetch game deals from the CheapShark API and return a clean list."""

    # The API URL. We ask for deals under $30, sorted by biggest savings.
    url = "https://www.cheapshark.com/api/1.0/deals"
    params = {
        "upperPrice": 30,      # Only games priced $30 or below
        "pageSize": 40,        # Get 40 deals
        "sortBy": "Savings"    # Sort by biggest discount
    }

    print("Fetching deals... please wait ⏳")

    # Send the request to the API
    response = requests.get(url, params=params)

    # Convert the response into a Python list of dictionaries (JSON)
    data = response.json()

    # We'll build a clean list with only the info we care about
    games = []

    for item in data:
        # Calculate the discount percentage (rounded to whole number)
        normal = float(item["normalPrice"])
        sale = float(item["salePrice"])

        # Avoid dividing by zero (just in case)
        if normal > 0:
            discount = round((normal - sale) / normal * 100)
        else:
            discount = 0

        # Add a clean dictionary for each game
        games.append({
            "title": item["title"],
            "normalPrice": normal,
            "salePrice": sale,
            "discount": discount,
            # CheapShark doesn't give genres, so we use a placeholder.
            # (You can improve this later!)
            "genre": "Unknown",
            # A direct link to the deal
            "link": "https://www.cheapshark.com/redirect?dealID=" + item["dealID"]
        })

    return games


def save_to_csv(games):
    """Save the list of games into a CSV file using pandas."""
    df = pd.DataFrame(games)            # Turn the list into a table
    df.to_csv("deals.csv", index=False) # Save it (no extra index column)
    print(f"✅ Saved {len(games)} deals to deals.csv")


# This runs only when you execute: python scraper.py
if __name__ == "__main__":
    games = fetch_deals()
    save_to_csv(games)