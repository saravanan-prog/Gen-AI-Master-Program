import requests

endPointUrl = "https://fakestoreapi.com/products"
data = requests.get(endPointUrl).json()

print("data====>",data)