from sqlalchemy import Column, Integer, String, Numeric, Boolean, DateTime
from sqlalchemy.sql import func
from .database import Base

class EmployeeMentalHealth(Base):
    __tablename__ = "employee_mental_health"

    employee_id = Column(Integer, primary_key=True)
    name = Column(String(100))
    age = Column(Integer)
    gender = Column(String(30))
    country = Column(String(50))
    job_role = Column(String(50))
    experience_years = Column(Numeric(4,1))
    work_mode = Column(String(20))
    hours_worked_per_week = Column(Numeric(4,1))
    productivity_score = Column(Numeric(3,1))
    mental_health_status = Column(String(20))
    burnout_score = Column(Integer)
    sleep_hours_per_day = Column(Numeric(3,1))
    exercise_frequency = Column(String(30))
    work_life_balance_rating = Column(Numeric(3,1))
    has_access_to_therapist = Column(Boolean)
    willing_to_return_onsite = Column(Boolean)
    remote_setup_satisfaction = Column(Numeric(3,1))
    internet_issues_frequency = Column(String(20))
    team_communication_effectiveness = Column(Numeric(3,1))
    created_at = Column(DateTime, server_default=func.now())
