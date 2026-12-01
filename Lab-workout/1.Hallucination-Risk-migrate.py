
from ollama import chat

# Trusted information
context = """
Student Name: Arun
Python Marks: 85
Java Marks: 90
Total Marks: 175
"""

# User question
question = "What are Arun's Python marks?"

# Instructions to reduce hallucination
prompt = f"""
You are a college student assistant.

Use only the trusted information below.

Trusted Information:
{context}

Rules:
1. Do not guess.
2. Do not create new information.
3. If the answer is missing, say "I don't know".
4. Give a simple answer.

Question:
{question}
"""

# Send prompt to local LLM
response = chat(
    model="llama3.2",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

# Display answer
print("AI Answer:")
print(response["message"]["content"])
