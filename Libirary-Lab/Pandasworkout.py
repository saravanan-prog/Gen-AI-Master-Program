import pandas as pd
from pathlib import Path

def seriesWorkout():
    data = pd.Series(["name","mark1","mark2","result"])
    for key,item in data.items():
        print("key==>",key,"item===>",item)


def dataFrameWorkout():

    data = {
        "name":["saravanan","ravi","rajesh","meena"],
        "Tamil":[10,85,75,65],
        "English":[100,85,85,65],
        "result":["pass","pass","pass","pass"]
    }

    dataFrame = pd.DataFrame(data)
    filepath = Path(__file__).parent/"student.xlsx"
    dataFrame.to_excel(filepath,index=False)
    print("Excel is crearted")

dataFrameWorkout()

def readExcelData():
    filepath = Path(__file__).parent/"sample.xlsx"
    employeeData = pd.read_excel(filepath)
    print(employeeData)

   


