from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.responses.create(
     model="gpt-4.1",
    input ="Explain Artificial Intelligence in simple English"
)



print(response.output_text)