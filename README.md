# CST1510 Data App

A Streamlit web application for exploring global COVID-19 data. Users register and log in, then search, chart and manage country-level data stored in a SQLite database.

## Features

- Register and log in (passwords are hashed with bcrypt)
- **Data page:** view, search and sort the data
- **Dashboard page:** summary figures and charts
- **Manage page:** add, edit and delete records
- Pages are protected: logged-out users cannot see the data

## Data

Country-level COVID-19 data from the disease.sh API (https://disease.sh/v3/covid-19/countries). `fetch_data.py` keeps eight columns (country, continent, cases, deaths, recovered, tests, population, active), removes rows with no cases or continent, and saves the result as `DATA/raw.csv`. `load_data.py` then copies it into a SQLite database.

## Project structure

```
CST1510_CW2/
├── main.py              home page: log in / register
├── fetch_data.py        API -> DATA/raw.csv
├── load_data.py         raw.csv -> SQLite database
├── requirements.txt
├── .gitignore
├── pages/
│   ├── 1_Data.py        view, search, sort
│   ├── 2_Dashboard.py   metrics and charts
│   └── 3_Manage.py      add / edit / delete rows
├── app_model/
│   ├── db.py            connect to the database
│   ├── schema.py        create tables
│   ├── users.py         register, login, bcrypt
│   ├── records.py       database operations on the COVID-19 data
│   └── session.py       who is logged in
└── DATA/
    ├── raw.csv
    └── app.db           (created by load_data.py, not on GitHub)
```

## Installation

1. Install Python 3.9 or newer.
2. Clone the repository and open the folder:
   ```
   git clone https://github.com/abyankhan7/CST1510_CW2.git
   cd CST1510_CW2
   ```
3. Create and activate a virtual environment.
   Windows:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
   macOS / Linux:
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```
4. Install the libraries:
   ```
   pip install -r requirements.txt
   ```

## Running the app

1. (Optional) download fresh data from the API:
   ```
   python fetch_data.py
   ```
2. Load the data into the database (required the first time, because the database file is not stored on GitHub):
   ```
   python load_data.py
   ```
3. Start the app:
   ```
   streamlit run main.py
   ```
4. In the browser, open the **Register** tab, create an account, then **Log in**.

## Testing

To check that the app works, try these steps:

1. Open a page such as Data while logged out. You should see a warning and no data.
2. Register with a password shorter than 8 characters. It should be refused.
3. Register a valid account, then log in. The Data, Dashboard and Manage pages should open.
4. On the Data page, search for a country and sort by a column.
5. On the Manage page, add a row, edit a value, then delete the row.

## Security notes

- Passwords are never stored in plain text; they are hashed with bcrypt.
- All database queries use `?` placeholders to prevent SQL injection.
- The database file, `.env` files and Streamlit secrets are listed in `.gitignore`, so they are never uploaded to GitHub.

## Author

Muhammad Abyan Khan, M01143376, CST1510 Coursework 2