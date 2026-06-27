# Game Deals Scraper & Data Dashboard

## Overview
A Python-based ETL (Extract, Transform, Load) pipeline and web dashboard that programmatically retrieves video game deals, processes the data for insights, and presents it through an interactive interface. 

## Features
* **Automated Data Extraction:** Interacts with the CheapShark REST API to fetch real-time, JSON-formatted data on discounted video games.
* **Data Transformation:** Utilizes the `pandas` library to clean the data, calculate accurate discount percentages, and structure the output into a persistent CSV format.
* **Interactive Dashboard:** Features a Flask-based web application that reads the processed dataset and allows users to dynamically filter results by maximum price and genre.
* **Deal Highlighting:** Implements conditional logic to visually flag high-value deals (discounts ≥ 50%) for quick decision-making.

## Technologies Used
* **Backend Pipeline:** Python, Requests, Pandas
* **Web Framework:** Flask
* **Frontend:** HTML5, CSS3, Jinja2 Templating

