import os
from dotenv import load_dotenv 

load_dotenv()

key = os.getenv("SARAVANAN")

print("Key available:", key )