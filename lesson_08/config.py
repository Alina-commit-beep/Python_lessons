import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

BASE_URL = os.getenv("YOUGILE_BASE_URL", "https://yougile.com/api-v2")
TOKEN = os.getenv("YOUGILE_TOKEN")
