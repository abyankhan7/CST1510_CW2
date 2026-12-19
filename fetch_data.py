"""
fetch_data.py - Week 8: get data from an API and save it as DATA/raw.csv.

Run it:  python fetch_data.py
"""

from pathlib import Path

import pandas as pd
import requests

# ---- Settings: the only part you change for your own data ----------------

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}
RECORDS_KEY = None                # the key that holds the list of records (None if the reply is already a list)

RENAME = {}                       # ugly column name -> short column name
KEEP = ["country", "continent", "cases", "deaths", "recovered", "tests", "population", "active"]
MUST_HAVE = ["cases", "continent"]   # drop any row that is empty in these columns

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


class DataFetcher:
    """Gets data from an API, tidies it and saves it as a CSV file."""

    def __init__(self, url, params, records_key, rename, keep, must_have, raw_file):
        self.url = url
        self.params = params
        self.records_key = records_key
        self.rename = rename
        self.keep = keep
        self.must_have = must_have
        self.raw_file = raw_file
        self.data = None              # the JSON reply, once fetched
        self.table = None             # the tidy table, once made

    def get_data(self):
        """Ask the API for data. Returns True if it worked, False if something went wrong."""
        try:
            response = requests.get(self.url, params=self.params, timeout=15)
            response.raise_for_status()          # turns 404, 500 ... into an error
            self.data = response.json()
            return True
        except requests.RequestException as error:
            print("Could not get the data:", error)
            return False

    def make_table(self):
        """Turn the JSON reply into a pandas table."""
        records = self.data[self.records_key] if self.records_key else self.data
        self.table = pd.json_normalize(records, sep="_")    # nested {"a": {"b": 1}} becomes column a_b

    def tidy_data(self):
        """Rename, keep and clean the columns."""
        self.table = self.table.rename(columns=self.rename)
        self.table = self.table[self.keep]
        self.table = self.table.dropna(subset=self.must_have)

    def save_data(self):
        """Save the table as a CSV file."""
        self.raw_file.parent.mkdir(exist_ok=True)
        self.table.to_csv(self.raw_file, index=False)
        print(f"Saved {len(self.table)} rows to {self.raw_file}")

    def run(self):
        """Get, tidy and save the data. Nothing is saved if the request fails."""
        if self.get_data():
            self.make_table()
            self.tidy_data()
            print(self.table.head())
            self.save_data()


if __name__ == "__main__":
    fetcher = DataFetcher(URL, PARAMS, RECORDS_KEY, RENAME, KEEP, MUST_HAVE, RAW_FILE)
    fetcher.run()