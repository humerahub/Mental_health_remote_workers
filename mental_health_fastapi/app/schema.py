from pydantic import BaseModel

class EmployeeInput(BaseModel):
    age: float
    gender: str
    country: str
    job_role: str
    experience_years: float
    work_mode: str
    hours_worked_per_week: float
    productivity_score: float
    burnout_score: float
    sleep_hours_per_day: float
    exercise_frequency: str
    work_life_balance_rating: float
    has_access_to_therapist: bool
    willing_to_return_onsite: bool
    remote_setup_satisfaction: float
    internet_issues_frequency: str
    team_communication_effectiveness: float
