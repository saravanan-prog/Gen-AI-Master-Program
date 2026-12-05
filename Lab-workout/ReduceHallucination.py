
# Step 1: Knowledge Base
college_data = {
    "principal": "Mr. Ravi Kumar",
    "location": "Chennai",
    "fees": "50000"
}

# Step 2: User Question
question = "Who is the principal?"

# Step 3: Retrieval
retrieved_data = None

for key, value in college_data.items():
    print("key===>",key,"value===>",value)
    if key in question.lower():
        retrieved_data = value
        

# Step 4: Generation
if retrieved_data is not None:
    print("Answer:", retrieved_data)
else:
    print("Sorry, information not available.")
