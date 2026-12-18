<div align="center">

# CST1510 Data App

**A Streamlit web app that lets students and analysts securely explore, chart, manage and ask an AI about global COVID-19 data.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

**Live app:** <paste-your-streamlit-link-here>

<img src="docs/screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

This app lets users register, log in and explore country-level COVID-19 data without writing any code. They can search and sort the data, view summary figures and charts, add, edit or delete records, and ask an AI assistant questions about the data. The data comes from the open disease.sh API (https://disease.sh) and is stored in a SQLite database.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – view, search and sort the data
- **Dashboard page** – metrics and charts built with Streamlit
- **Manage page** – add, edit and delete records
- **Ask AI page** – chat with an AI assistant (Groq or OpenAI) about a summary of the data
- **Automatic tests** – pytest checks for users, data functions and the AI helper, with no internet or API key needed
- **External data** – fetched from the disease.sh API and loaded into the database

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt |
| Data | pandas, requests |
| AI | openai library (Groq or OpenAI models) |
| Testing | pytest |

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

The disease.sh API does not need an API key. Only the **Ask AI** page needs one, and every other page works without it.

1. Get a free key at [console.groq.com](https://console.groq.com) (an OpenAI key also works).
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
3. Put your key in it:
   ```toml
   AI_API_KEY = "your-key-here"
   ```
4. Restart the app.

`.streamlit/secrets.toml` is listed in `.gitignore`. **Never commit this file.** Without a key, the Ask AI page shows setup instructions instead of an error.

To switch from Groq to OpenAI, change `AI_PROVIDER` at the top of `app_model/ai.py`.

### Run the tests

```bash
python -m pytest
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to view, search and sort the data.
3. Open the **Dashboard** page to see summary figures and charts.
4. Open the **Manage** page to add, edit or delete records.
5. Open the **Ask AI** page and ask questions such as "How many rows are there for each continent?"

<img src="docs/screenshot-login.png" alt="Login page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / home)
├── pages/
│   ├── 1_Data.py        # View, search and sort the data
│   ├── 2_Dashboard.py   # Metrics and charts
│   ├── 3_Manage.py      # Add, edit and delete records
│   └── 4_Ask_AI.py      # Chat with an AI about the data
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions
│   ├── users.py         # User registration and login
│   ├── records.py       # CRUD functions for records
│   ├── session.py       # Login state and page protection
│   └── ai.py            # Builds the data summary and asks the AI
├── tests/
│   └── test_project.py  # Automatic checks (no internet needed)
├──