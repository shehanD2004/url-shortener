import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:pass@db:5432/urlshortener")
    BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")

settings = Settings()