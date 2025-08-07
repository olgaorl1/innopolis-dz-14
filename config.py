import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
USER_LIMIT_PER_HOUR = int(os.getenv("USER_LIMIT_PER_HOUR", 10))
USER_LIMIT_CONTEXT = int(os.getenv("USER_LIMIT_CONTEXT", 500))