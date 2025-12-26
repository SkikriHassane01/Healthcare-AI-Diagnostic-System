from dotenv import load_dotenv
import os

load_dotenv()


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'my_production_secret_key')
    DEBUG = os.environ.get('FLASK_DEBUG', 'true').lower() in ('1', 'true', 'yes')
    CORS_ORIGINS = [
        origin.strip()
        for origin in os.environ.get(
            'CORS_ORIGINS',
            'http://localhost:3000,http://127.0.0.1:3000'
        ).split(',')
        if origin.strip()
    ]

    # Database (supports DATABASE_URL or individual DB_* variables)
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'postgresql://{}:{}@{}:{}/{}'.format(
        os.environ.get("DB_USERNAME", 'postgres'),
        os.environ.get("DB_PASSWORD", 'postgres'),
        os.environ.get("DB_HOST", 'db'),
        os.environ.get("DB_PORT", '5432'),
        os.environ.get("DB_NAME", 'healthcare_ai')
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False  # Turn off update messages from sqlalchemy