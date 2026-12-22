import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "super-secret-key-production-change-me")
    DEBUG = os.environ.get("DEBUG", "False").lower() == "true"
    DATABASE = "database.db"
