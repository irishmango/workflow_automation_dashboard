import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://admin:admin@db/workflow_db"
)

# Support one or multiple origins via env (comma-separated). Defaults to 5173 and 5174.
raw_origins = os.getenv(
    "ALLOWED_ORIGINS",
    os.getenv("FRONTEND_ORIGIN", "http://localhost:5173,http://localhost:5174"),
)
ALLOWED_ORIGINS = [o.strip() for o in raw_origins.split(",") if o.strip()]