
from pathlib import Path
filePath = Path(__file__).parent/"Prompt.txt"



def getFileData():
    if filePath.exists():
        with open(filePath,"r",encoding="UTF-8") as file:
            content = file.read()
    else:
        content = "File not found !!!"
    return content



def addContent(data):
    with open(filePath,"a") as fs:
        fs.write(data)

#delete file
def deleteFile():
   if filePath.exists():
      filePath.unlink()
      print("file is deleted")  


data = getFileData()
print(data)
