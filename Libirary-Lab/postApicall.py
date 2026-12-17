import requests

endpointurl ="http://localhost:11434/api/generate"
payload = {
    "model": "llama3.2",
    "prompt":"Explain python",
    "stream":False
}

response = requests.post(endpointurl,json=payload)

data = response.json()

print("Data====>",data['response'])