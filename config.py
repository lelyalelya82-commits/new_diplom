import os

BASE_URL: str = os.getenv("POISKKINO_BASE_URL", "https://api.poiskkino.dev")
TOKEN: str = os.getenv("POISKKINO_TOKEN", "ваш_токен")
TIMEOUT: int = 30
