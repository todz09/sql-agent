import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile")
DB_PATH = os.getenv("DB_PATH", "data/company.db")
MAX_ROWS = int(os.getenv("MAX_ROWS", "100"))