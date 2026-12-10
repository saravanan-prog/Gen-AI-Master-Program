
# Prmitive Data types

studentName         =   "saravanan"
RegisterNumber      =   1148
studentAvaialble    =   True               
studentScore        =   22.5

PrmitiveTyperesult = f""" 
Primitive Results
*****************
studentName DataType ====>  {type(studentName)}
RegisterNumber DataType===> {type(RegisterNumber)}
studentAvaialble DataType==> {type(studentAvaialble)}
studentScore  DataType ====>  {type(studentScore)}
"""

print(PrmitiveTyperesult)

# Non Primitive Data types

skills              =   ["React","Angular","Node","Gen Ai"] 
habits              =   ("smoke","dirnk","football","voleyball")

studentMarks = {
    "tamil" : 100,
    "English":95,
    "maths":85,
    "science":82,
    "social-science":85
}



nonPrimitiveTypeResult = f"""
Non Primitive Type Result
************************
skills  DataType ====> {type(skills)}
habits   DataType ====> {type(habits)}
studentMarks   DataType ====> {type(studentMarks)}

"""

print(nonPrimitiveTypeResult)

