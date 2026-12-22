from ollama import chat

model = "llama3.2"


response = chat(
    model = model,
    messages = [
        {
            "role":"system",
            "content":"your are a python trainner"
        },
        {
            "role":"user",
            "content":"I am Fresher"
        },
        {
            "role":"system",
            "content":"Explain me python varaibales three lines"
        },
        {
            "role":"system",
            "content":"use simple english words"
        },
    ]
)


print("response====>",response)