import tiktoken
import time


query = "Explain Python concepts"
encoding = tiktoken.get_encoding("cl100k_base")

startingTime = time.time()

def convertToken(text):
    time.sleep(5)
    token = encoding.encode(text)
    return token


def convertText(token):
    text = encoding.decode(token)
    return text

print("Starting time ====>",startingTime)
token = convertToken(query)
endingTime =  time.time()
print("Ending time ====>",endingTime)
latency = startingTime - endingTime

print("Latency====>",latency)

print("token====>",token)
print("de Token===>",convertText(token))
print("Length of token ===>",len(token))