import os, shutil, joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from app.database import SessionLocal
from app.models import EmployeeMentalHealth
from .preprocess import build_preprocessor
from .model import build_model

ACTIVE_MODEL = "models/active/model_latest.pkl"
ARCHIVE_DIR = "models/archive"


DROP_COLUMNS = [
    "Employee_ID",
    "Name",
    "Mental_Health_Status"
]


def fetch_data():
    db = SessionLocal()
    # records = db.query(EmployeeMentalHealth).all()
    # db.close()
    try:
        records = db.query(EmployeeMentalHealth).all()
        print(f"Successfully connected to DB. Records fetched: {len(records)}")  # << CONSOLE STATEMENT
    except Exception as e:
        print("DB connection failed:", e)
        records = None
    finally:
        db.close()

    if not records:
        return None

    data = []
    for r in records:
        data.append({
            "Employee_ID": r.employee_id,
            "Name": r.name,
            "age": r.age,
            "gender": r.gender,
            "country": r.country,
            "job_role": r.job_role,
            "experience_years": float(r.experience_years),
            "work_mode": r.work_mode,
            "hours_worked_per_week": float(r.hours_worked_per_week),
            "productivity_score": float(r.productivity_score),
            "burnout_score": r.burnout_score,
            "sleep_hours_per_day": float(r.sleep_hours_per_day),
            "exercise_frequency": r.exercise_frequency,
            "work_life_balance_rating": float(r.work_life_balance_rating),
            "has_access_to_therapist": r.has_access_to_therapist,
            "willing_to_return_onsite": r.willing_to_return_onsite,
            "remote_setup_satisfaction": float(r.remote_setup_satisfaction),
            "internet_issues_frequency": r.internet_issues_frequency,
            "team_communication_effectiveness": float(r.team_communication_effectiveness),
            "Mental_Health_Status": r.mental_health_status
        })

    return pd.DataFrame(data)


def train_model():
    print("Training started")

    df = fetch_data()
    if df is None or len(df) < 20:
        print("Not enough data")
        return

    X = df.drop(columns=DROP_COLUMNS)
    y = df["Mental_Health_Status"]

    num_cols = X.select_dtypes(include=["int64", "float64"]).columns
    cat_cols = X.select_dtypes(include=["object", "bool"]).columns

    model = build_model(build_preprocessor(num_cols, cat_cols))

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, stratify=y, random_state=42
    )

    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))

    os.makedirs("models/active", exist_ok=True)
    os.makedirs(ARCHIVE_DIR, exist_ok=True)

    if not os.path.exists(ACTIVE_MODEL) or acc > joblib.load(ACTIVE_MODEL).score(X_test, y_test):
        if os.path.exists(ACTIVE_MODEL):
            shutil.copy(ACTIVE_MODEL, f"{ARCHIVE_DIR}/model_backup.pkl")

        joblib.dump(model, ACTIVE_MODEL)
        print(f"New model promoted | Accuracy: {acc:.2f}")
    else:
        print("New model rejected")
