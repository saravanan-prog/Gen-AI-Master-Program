import ollama

modelname = ["llama3.2","gemma3","mistral"]
promptData = f"""
   Your are python trainer
   teach me below topics:
     **variables**
     **data types**

    i am fresher
    use simple english word
    explin to  me maximum two lines.
"""

for model in modelname:
    print(model)
    print("****************")
    response = ollama.generate(
        model  = model,
        prompt = promptData,
        stream = False
    )
    print("response ====>",response['response'])