from google import genai

client = genai.Client()       # Establish the connection with api key real model

response = client.models.generate_content(
    model    = "gemini-3.5-flash-lite",
    contents = "Explain how AI works in a few words",
)

print("response====>",response)

print(response.text)