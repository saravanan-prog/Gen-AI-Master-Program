import math


sentence1 = [20,19,27]
sentence2 = [22, 25, 28]

dot_product = sum( a * b  for a,b in zip(sentence1,sentence2))

magnitude1 = math.sqrt(sum(a * a for a in sentence1))
magnitude2 = math.sqrt(sum(a * a for a in sentence2))
result = dot_product / (magnitude1 * magnitude2)

print("dot_product=====>",dot_product)
print("magnitude1====>",magnitude1)
print("magnitude1====>",result)