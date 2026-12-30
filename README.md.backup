# Restaurant App

A simple command-line restaurant ordering application written in Python.

## Features

- Displays the restaurant menu
- Accepts orders with multiple items and quantities
- Calculates order totals
- Saves, lists, views, and deletes orders using SQLite
- Includes automated tests

## Run the application

Requires Python 3.14 or newer.

Run: `python3 main.py`

## Run the tests

Install pytest if needed.

Run: `python3 -m pytest -v`

## Run with Docker

Build the image: `docker build -t restaurant-app-v2:1.0 .`

Create a data folder: `mkdir -p data`

Run the application:

`docker run --rm -it -e RESTAURANT_DB_PATH=/data/restaurant.db -v "$PWD/data:/data" restaurant-app-v2:1.0`
