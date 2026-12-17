


#append() -> add the element last index

def appendList():
    studentList = ["Arun", "Priya", "Ravi", "Kumar", "Meena"]
    studentList.append("Manjula")
    studentList.append("Barkavi")
    studentList.append("Kishore")
    print("studentList ====>",studentList)

#appendList()

def insertNewPerson():
    studentList = ["Arun", "Priya", "Ravi", "Kumar", "Meena"]
    studentList.insert(2,"Ramesh")
    studentList.insert(0,"Saravanan")
    print("studentList ====>",studentList)

#insertNewPerson()


def listCompher(numbers):
    multiply5 = [ number * 5 for number in numbers]

    print("Multiply 5===>",multiply5)

listCompher( [10,20,30] )


