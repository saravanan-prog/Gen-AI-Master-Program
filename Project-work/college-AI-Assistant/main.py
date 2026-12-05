import os

# Get current Python file location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Create complete file path
file_path = os.path.join(BASE_DIR, "college_data.txt")

# Read college information

with open(file_path, "r") as file:
    knowledge_base = file.readlines()




college_data = {}

for item in knowledge_base:
    key, value = item.split(":", 1)
    key = key.lower().replace(" ","")
    college_data[key.strip()] = value.strip()
    
print(college_data)

# Step 2: User Question
question = "what is my examfees?"

print("===>",question.lower())
# Step 3: Retrieval
retrieved_data = None

for key, value in college_data.items():
    if key in question.lower():
        retrieved_data = value
        

# Step 4: Generation
if retrieved_data is not None:
    print("Answer:", retrieved_data)
else:
    print("Sorry, information not available.")




