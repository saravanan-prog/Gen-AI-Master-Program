
person = {
    "name" :"saravanan",
    "age":15,
    "voterStatus":None
}

if person['age'] > 18:
    person['voterStatus'] = 'Eligible'
elif person['age'] < 5:
    person["voterStatus"] = 'child'
else:
    person["voterStatus"] = 'Not Elgible'


print("Person====>",person)



studentMark = 'Z'

match(studentMark):
    case "A":
        print("First Class")
        
    case "B":
        print("Second Class")

    case "C":
        print("Third Class")

    case _:
        print("Invalid Grade")

    
