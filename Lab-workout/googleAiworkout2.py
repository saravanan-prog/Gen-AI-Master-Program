import os
from google import genai

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

tools = [
    {
        'type': 'google_search',
    },
]

generation_config = {
    'max_output_tokens': 65536,
    'thinking_level': 'high',
}

response = client.interactions.create(
    model='models/gemini-4-hydrogen',
    input = "Explain to me what is java in one line.",
    tools=tools,
    generation_config=generation_config,
)
print("response====>",response)
print("Steps===>",response.steps[-1])


