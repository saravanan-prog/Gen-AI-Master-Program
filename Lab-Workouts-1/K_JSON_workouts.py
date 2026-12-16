import json


apiResponse = '{"statusCode": 200,"statusMessage": "scuccess"}'

responseDict = json.loads(apiResponse)


print(responseDict)