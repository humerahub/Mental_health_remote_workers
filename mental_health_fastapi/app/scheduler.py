from apscheduler.schedulers.background import BackgroundScheduler
from app.ml.train import train_model

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(train_model, "interval", minutes=10)
    scheduler.start()
