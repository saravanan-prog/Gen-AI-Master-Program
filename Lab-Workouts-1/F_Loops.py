
def basicUnderstand():
    students = [
        {
            "name":"Rajesh",
            "course":"Python"
        },
        {
            "name":"Rajesh",
            "course":"Python"
        }
    ]

    for student in students:
        print("student Name====>",student['name']," Picked course is ===>",student['course'])




basicUnderstand()





def forLoopUnderstand():
    employee = {
        "name" : "saravanan",
        "age": 25,
        "work":"TCS",
        "Desigination":"AI Engineer"
    }

    for key,value in employee.items():
        print("Key====>",key,"value===>",value)

