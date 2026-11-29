# Medivora AI - 30-Day Hospital Readmission Risk Dashboard

**Course:** Programming for AI | **Assignment 2** | Federal Urdu University of Arts, Science and Technology

## Problem
Hospitals lose money and patients suffer when diabetic patients are readmitted within 30 days of
discharge. This project builds a Streamlit dashboard with a small EHR module and (in the final
project) an ML **classification** model that predicts whether a patient will be readmitted within
30 days, so doctors can plan follow-up care early.

## Dataset
[UCI - Diabetes 130-US Hospitals for Years 1999-2008](https://archive.ics.uci.edu/dataset/296)
(about 100,000 hospital encounters; target: `readmitted`). It will be used for EDA and model
training in the final project. **For Assignment 2 the dashboard uses a generated dummy dataset
with the same kind of columns, and predictions are simulated.**

## Features (Assignment 2)
- Separate **Sign up** and **Log in** pages with input validation
- **SQLite** database; passwords hashed with **bcrypt** (never stored in plain text)
- Account lock after 5 failed logins (5 minutes)
- Dashboard with KPIs and charts
- EHR module: patient personal info, medical history, diagnosis, medications, insurance,
  clinical notes, and appointments (add / view / edit / delete)
- Readmission risk predictor (simulated) and data explorer

## Project structure
```
app.py              entry point
config.py           settings (reads .env)
auth/               validation, bcrypt hashing, login/signup logic
database/db.py      SQLite tables and queries
views/              login, signup, dashboard, patients, predict, explorer
utils/              dummy data, simulated predictor, CSS
requirements.txt    dependencies
.env.example        example configuration
```

## Installation
```bash
# 1. clone
git clone <your-repo-link>
cd medivora_streamlit

# 2. create and activate virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 3. install dependencies
pip install -r requirements.txt

# 4. (optional) configuration
copy .env.example .env         # Windows   (cp .env.example .env on macOS/Linux)
```

## Run
```bash
streamlit run app.py
```
Open http://localhost:8501, sign up, then log in. The database file `data/medivora.db` is created
automatically on first run.

## Security notes
- `.env`, `*.db`, `venv/` and `__pycache__/` are excluded using `.gitignore`
- Parameterized SQL queries prevent SQL injection
- Each user can only see their own patients and appointments
- No real patient data is included; all dashboard data is dummy data

## Future work (final project)
Data preprocessing, full EDA, training and comparing classifiers (Logistic Regression,
Random Forest, XGBoost), evaluation (ROC-AUC, recall, confusion matrix) and real predictions.
