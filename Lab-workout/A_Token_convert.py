import tiktoken

text = "I love learning Generative AI"

encoding = tiktoken.get_encoding("cl100k_base")

tokens = encoding.encode(text)

print("Input Text:", text)
print("Tokens:", tokens)
print("Token Count:", len(tokens))