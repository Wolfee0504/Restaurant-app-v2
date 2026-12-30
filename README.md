# Restaurant App

A simple command-line restaurant ordering application written in Python. It accepts orders, calculates totals, and stores order data in SQLite.

## Features

- Displays the restaurant menu
- Accepts orders with multiple items and quantities
- Calculates order totals
- Saves, lists, views, and deletes orders using SQLite
- Includes automated tests
- Runs in Docker with persistent SQLite storage

## Requirements

- Python 3.14 or newer
- pytest for running tests
- Docker for the containerized version

## Run locally

From the project directory, run:

```bash
python3 main.py
```

The application creates and uses an SQLite database. To choose a database path, set the `RESTAURANT_DB_PATH` environment variable.

## Run the tests

Install pytest if needed:

```bash
python3 -m pip install pytest
```

Run the test suite:

```bash
python3 -m pytest -v
```

## Run with Docker

Build the image:

```bash
docker build -t restaurant-app-v2:1.0 .
```

Create a host directory for database storage:

```bash
mkdir -p data
```

Run the application:

```bash
docker run --rm -it \
  -e RESTAURANT_DB_PATH=/data/restaurant.db \
  -v "$PWD/data:/data" \
  restaurant-app-v2:1.0
```

The `data` directory is mounted into the container at `/data`. The SQLite database is stored there, so it remains on the host after the container exits.

## Run GitHub Actions

The GitHub Actions workflow runs the automated tests when code is pushed or a pull request is opened. Results are available in the repository's **Actions** tab.
