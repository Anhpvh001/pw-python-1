import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")
USERNAME = os.getenv("USERNAME", "abc")
PASSWORD = os.getenv("PASSWORD", "123qwe")
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
