college_data = {
    "Principal": "Mr. Ravi Kumar",
    "location": "Chennai",
    "fees": "50000"
}

question = "Where is the college location"

tokenList =  question.split(" ")
contextAnwer = None
for token in tokenList:
    for key,value in college_data.items():
        if token in key.lower():
            contextAnwer = value
            break
        else:
            contextAnwer = "I dont have the information"

print("Qusetion:",question)
print("Context Answer ====>",contextAnwer)
        