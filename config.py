import dotenv
import os


dotenv.load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
START_IMAGE = os.getenv('START_IMAGE')
HOST = os.getenv('HOST')
PORT = int(os.getenv('PORT'))
USER = os.getenv('USER')
PASSWORD = os.getenv('PASSWORD')
DB = os.getenv('DB')
ADMIN_URL = os.getenv("ADMIN_URL")
DAYS = int(os.getenv("DAYS"))