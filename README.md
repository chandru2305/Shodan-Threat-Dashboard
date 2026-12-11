# Shodan Threat Dashboard

A small Flask dashboard that displays mock threat-device data on an interactive map.

The dashboard is currently an offline demonstration: it uses static sample records rather than live Shodan search results. Leaflet and OpenStreetMap provide the map interface.

## Features

- Interactive map with device markers
- Popups showing IP, port, service, and organization
- Reload button for refreshing device data
- CSV export for the displayed mock records
- Standalone Shodan API credential check script

## Project Structure

```text
.
|-- app.py                 # Flask application and mock data
|-- est.py                 # Standalone Shodan API credential check
|-- templates/
|   `-- index.html         # Dashboard UI and map logic
`-- README.md
```

## Requirements

- Python 3
- Flask
- pandas
- Shodan Python package (only needed for `est.py`)

## Setup

Create and activate a virtual environment:

```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

Install the dependencies:

```bash
pip install flask pandas shodan
```

## Run the Dashboard

From the project directory:

```bash
python app.py
```

Open `http://127.0.0.1:5000` in a browser.

## Routes

| Route | Description |
| --- | --- |
| `/` | Dashboard page |
| `/data` | Mock device records in JSON format |
| `/export` | Download mock records as `devices.csv` |

## Shodan API Check

`est.py` checks whether a configured Shodan API key is valid and prints the account plan and available credits.

Do not commit API keys to source control. Prefer loading the key from an environment variable or a local `.env` file that is excluded by `.gitignore`.

## Security Note

The repository currently contains a `.env` file and a Shodan API check script. Review them before sharing the repository. If any real API key has been committed, revoke it and create a replacement key.

## Limitations

- Device data is static mock data, not live Shodan results.
- The map interface requires internet access for Leaflet and OpenStreetMap resources.
- The Flask development server is not intended for production use.
