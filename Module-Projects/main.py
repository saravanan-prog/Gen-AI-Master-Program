import requests

endPointUrl = "http://localhost:11434/api/generate"

charimain = "Yogesh"

WelcomeMessage = f""""
    Welcome to DAV Pulic school 
    our chairman name is {charimain}
"""

print(WelcomeMessage)



while True:
    query = input("Enter your Query :")

    if query == "exit":
        break


    payload = {
        "model":"student-Davschool-Assist:latest",
        "prompt":query,
        "stream": False
    }

    response = requests.post(endPointUrl, json = payload )

    result = response.json()


    print("final Response of AI ====>",result['response'])