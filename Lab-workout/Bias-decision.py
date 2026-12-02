candidates = [
    {"name": "Arun", "gender": "Male", "selected": 1},
    {"name": "Kumar", "gender": "Male", "selected": 1},
    {"name": "Ravi", "gender": "Male", "selected": 1},
    {"name": "Priya", "gender": "Female", "selected": 0},
    {"name": "Divya", "gender": "Female", "selected": 0},
    {"name": "Anu", "gender": "Female", "selected": 1}
]

male    = [c for c in candidates if c["gender"] == "Male"]
female  = [c for c in candidates if c["gender"] == "Female"]

male_rate = sum(c["selected"] for c in male) / len(male) * 100

female_rate = sum(c["selected"] for c in female) / len(female) * 100

print("Male Selection:", male_rate, "%")
print("Female Selection:", female_rate, "%")

if male_rate != female_rate:
    print("Possible Gender Bias Detected!")
else:
    print("Selection rates are equal!")