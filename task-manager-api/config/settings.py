import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "secure-task-manager-prod-key-9988")
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URI", "sqlite:///tasks.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = os.environ.get("DEBUG", "False").lower() == "true"
