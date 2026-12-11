<div align="center">

# CST1510 Data App

**A Streamlit web app that lets students and analysts securely explore, chart and manage global COVID-19 data.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

<img src="docs/screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

This app lets users register, log in and explore country-level COVID-19 data without writing any code. They can search and sort the data, view summary figures and charts, and add, edit or delete records. The data comes from the open disease.sh API (https://disease.sh) and is stored in a SQLite database.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – view, search and sort the data
- **Dashboard page** – metrics and charts built with Streamlit
- **Manage page** – add, edit and delete records
- **External data** – fetched from the disease.sh API and loaded into the database

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt |
| Data | pandas, requests |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/abyankhan7/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

The disease.sh API does not need an API key, so no configuration is required to run the app. If a service that needs a key is added later, store it in `.streamlit/secrets.toml`, which is listed in `.gitignore`. **Never commit this file.**

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to view, search and sort the data.
3. Open the **Dashboard** page to see summary figures and charts.
4. Open the **Manage** page to add, edit or delete records.

<img src="docs/screenshot-login.png" alt="Login page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / home)
├── pages/
│   ├── 1_Data.py        # View, search and sort the data
│   ├── 2_Dashboard.py   # Metrics and charts
│   └── 3_Manage.py      # Add, edit and delete records
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions
│   ├── users.py         # User registration and login
│   ├── records.py       # CRUD functions for records
│   └── session.py       # Login state and page protection
├── DATA/                # Raw data and SQLite file
├── docs/                # Screenshots used in this README
├── fetch_data.py        # Downloads data from the API
├── load_data.py         # Loads the data into SQLite
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- The database file, `.env` files and `.streamlit/secrets.toml` are listed in `.gitignore`, so they are never uploaded to GitHub.
- Protected pages check `st.session_state` and stop logged-out users from seeing any data.

## Author

**Muhammad Abyan Khan** · M01143376 · [GitHub](https://github.com/abyankhan7)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** [disease.sh](https://disease.sh) – open COVID-19 API
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html), [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** Claude (Anthropic) was used to help structure and proofread this README and the project report.