
externalData = [
    "we have leave for 6 days per month",
    "Every month we have outing",
    "Weekly Birthday bash celebration here"
]

question = "what is birthday policy"

tokenList = question.split(" ")

for token in tokenList:
    for line in externalData:
        if(token in line.lower()):
            context = line
            break


print("context Answer=====>",context)

