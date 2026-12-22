import ollama

modelname = "llama3.2"
promptData = f"""
   Your are python trainer
   teach me below topics:
     **variables**
     **data types**

    i am fresher
    use simple english word
    explin to  me maximum two lines.
"""


response = ollama.generate(
   model  = modelname,
   prompt = promptData,
   stream = False
)

print("response ====>",response['response'])