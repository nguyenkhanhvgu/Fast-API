import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings:
    """
    Application settings loaded from environment variables
    """
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:vinamilk1@localhost:5432/fastapi_tutorial")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-here")
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", 8000))

settings = Settings()
