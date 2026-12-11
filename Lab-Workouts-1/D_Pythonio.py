
studentRegnum  = input("Enter the Register Number:")
studentName    = input("Enter The student Name:")
tamil          = input("Enter Tamil mark:")
english        = input("Enter English mark:")
maths          = input("Enter maths mark:")
science        = input("Enter science mark:")
social         = input("Enter social mark:")
result         = float(tamil) + float(english) + float(maths) + float(science) + float(social)
avgMark        = result / 5


ouput = f"""
    STUDENT MANANGEMENT APPLICATION
    --------------------------------
    RegisterNumber - {studentRegnum}
    student Name -  {studentName}
    Tamil   - {tamil}
    English - {english}
    maths - {maths}
    science - {science}
    social - {social}
    Result  =====> {result}
    AvG     ====> {avgMark}
    


"""

print(ouput)