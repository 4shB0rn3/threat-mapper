import os 
from dotenv import load_dotenv

load_dotenv()

class Config:
    SHODAN_API_KEY = os.getenv("SHODAN_API_KEY")
    VIRUSTOTAL_API_KEY = os.getenv("VIRUSTOTAL_API_KEY")
    ABUSEIPDB_API_KEY = os.getenv("ABUSEIPDB_API_KEY")
    SECURITYTRAILS_API_KEY = os.getenv("SECURITYTRAILS_API_KEY")
    KIMI_API_KEY = os.getenv("KIMI_API_KEY")
    KIMI_BASE_URL = os.getenv("KIMI_BASE_URL")
    KIMI_MODEL = os.getenv("KIMI_MODEL")
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///threat_mapper.db")
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"

    @classmethod
    def validate(cls):
        missing = []
        if not cls.SHODAN_API_KEY:
            missing.append("SHODAN_API_KEY")
        if not cls.KIMI_API_KEY:
            missing.append("KIMI_API_KEY")
        if missing:
            print(f"Warning: Missing API keys: {', '.join(missing)}")
        else:
            print("All API keys loaded successfully")