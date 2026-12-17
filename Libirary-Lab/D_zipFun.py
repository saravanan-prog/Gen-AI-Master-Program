import math

list1 = [22,55,66]
list2 = [1,2,3]


for s1,s2 in  zip(list1,list2):
    print(f"""{(s1,s2)}""")


calc =  sum( a + b for a,b in zip(list1,list2))


sqrtValue = math.sqrt(calc)

print("sqrtValue====>",sqrtValue)