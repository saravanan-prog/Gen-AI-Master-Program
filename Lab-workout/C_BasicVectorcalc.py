import ollama
import math

sentence1 = "I am happy today"
sentence2 = "Today I feel very happy"


response1 = ollama.embed(
    model = "nomic-embed-text",
    input = sentence1
)

response2 = ollama.embed(
    model = "nomic-embed-text",
    input = sentence2
)

vector1 = response1["embeddings"][0]
vector2 = response2["embeddings"][0]

print("Response====>",response1)