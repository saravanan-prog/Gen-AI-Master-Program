from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")

clinet = genai.Client(api_key = google_api_key )

response = clinet.models.generate_content(
    model = "gemini-3.8-flash",
    contents ="explain python two lines"
)

print("response===>",response.text)