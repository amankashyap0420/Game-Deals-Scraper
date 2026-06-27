# app.py
# -------------------------------------------------------------
# This is our web application. It reads deals.csv and shows
# the games in a web page, with filters for genre and price.
# -------------------------------------------------------------

from flask import Flask, render_template, request
import pandas as pd

# Create the Flask app
app = Flask(__name__)


@app.route("/")
def home():
    # Read the data we scraped earlier
    df = pd.read_csv("deals.csv")

    # -------------------------------
    # GET THE FILTER VALUES FROM URL
    # Example URL: /?max_price=15&genre=Action
    # request.args.get() reads values from the URL safely.
    # -------------------------------
    max_price = request.args.get("max_price")
    genre = request.args.get("genre")

    # -------------------------------
    # APPLY THE PRICE FILTER
    # -------------------------------
    if max_price:
        # Keep only rows where salePrice <= the chosen max price
        df = df[df["salePrice"] <= float(max_price)]

    # -------------------------------
    # APPLY THE GENRE FILTER
    # -------------------------------
    if genre and genre != "All":
        df = df[df["genre"] == genre]

    # Get a list of all unique genres for the dropdown menu
    all_genres = pd.read_csv("deals.csv")["genre"].unique().tolist()

    # Convert the table into a list of dictionaries for the HTML page
    games = df.to_dict(orient="records")

    # Send everything to the HTML template
    return render_template(
        "index.html",
        games=games,
        all_genres=all_genres
    )


# Run the app
if __name__ == "__main__":
    # debug=True automatically reloads when you change code
    app.run(debug=True)