import configparser
import json
import os
import sqlite3
from flask import Flask, jsonify

CONFIG_FILE = "config.ini"
DB_FILE = "config_data.db"

app = Flask(__name__)


def parse_config(file_path: str) -> dict:
    """
    Reads an INI configuration file, extracts key-value pairs into a dictionary,
    and handles missing or unreadable file errors gracefully.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Configuration file '{file_path}' not found.")

    config = configparser.ConfigParser()
    try:
        read_files = config.read(file_path)
        if not read_files:
            raise IOError(f"Unable to read configuration file '{file_path}'.")

        parsed_data = {}
        for section in config.sections():
            parsed_data[section] = dict(config.items(section))

        return parsed_data

    except configparser.Error as e:
        raise ValueError(f"Error parsing configuration file: {e}")


def display_results(data: dict) -> None:
    """Prints the parsed configuration in the required output format."""
    print("Configuration File Parser Results:")
    for section, pairs in data.items():
        print(f"{section}:")
        for key, value in pairs.items():
            print(f"- {key}: {value}")
        print()


def save_to_database(data: dict, db_path: str = DB_FILE) -> None:
    """Saves the extracted dictionary as JSON data inside a SQLite database."""
    json_payload = json.dumps(data)
    try:
        with sqlite3.connect(db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS configurations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    config_json TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cursor.execute(
                "INSERT INTO configurations (config_json) VALUES (?)",
                (json_payload,)
            )
            conn.commit()
    except sqlite3.Error as e:
        raise RuntimeError(f"Database error while saving JSON: {e}")


@app.route("/config", methods=["GET"])
def get_configuration():
    """GET endpoint to fetch the latest saved JSON configuration from the database."""
    try:
        with sqlite3.connect(DB_FILE) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT config_json FROM configurations ORDER BY id DESC LIMIT 1"
            )
            row = cursor.fetchone()

        if row is None:
            return jsonify({"error": "No configuration data found in database."}), 404

        return jsonify(json.loads(row[0])), 200

    except sqlite3.Error as e:
        return jsonify({"error": f"Database error: {e}"}), 500


if __name__ == "__main__":
    try:
        # 1. Parse config.ini
        extracted_config = parse_config(CONFIG_FILE)

        # 2. Display formatted output
        display_results(extracted_config)

        # 3. Save as JSON in SQLite database
        save_to_database(extracted_config)
        print("Configuration successfully saved as JSON to database.")

        # 4. Start Flask server to serve GET requests
        app.run(host="0.0.0.0", port=5000)

    except Exception as err:
        print(f"Error: {err}")
