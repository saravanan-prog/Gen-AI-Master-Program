
# Prmitive Data types

studentName         =   "saravanan"
RegisterNumber      =   1148
studentAvaialble    =   True               
studentScore        =   22.5
studentResult       =   None

PrmitiveTyperesult = f""" 
Primitive Results
*****************
studentName DataType ====>  {type(studentName)}
RegisterNumber DataType===> {type(RegisterNumber)}
studentAvaialble DataType==> {type(studentAvaialble)}
studentScore  DataType ====>  {type(studentScore)}
studentResult  DataType ====>  {type(studentResult)}
"""

print(PrmitiveTyperesult)

# Non Primitive Data types

skills              =   ["React","Angular","Node","Gen Ai","React"]            # list
habits              =   ("smoke","dirnk","football","voleyball","smoke")       # tuple
student_subjects    =   {"tamil","tamil","english","english","maths","maths"}  # Set 

#dist
studentMarks = {
    "tamil" : 100,
    "English":95,
    "maths":85,                   
    "science":82,
    "social-science":85
}
 

nonPrimitiveTypeResult = f"""
Non-Prmitive Example
*********************
skills variable Type ===> {type(skills)}  Holding data is  =====> {skills}
habits variable Type ===> {type(habits)}  Holding data is  =====> {habits}
student_subjects variable Type ===> {type(student_subjects)}  Holding data is  =====> {student_subjects}
studentMarks variable Type ===> {type(studentMarks)}  Holding data is  =====> {studentMarks}

"""

print(nonPrimitiveTypeResult)

