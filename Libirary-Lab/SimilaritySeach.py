

import numpy as np

sentence1 = np.array([1, 2, 3]) 
sentence2 = np.array([2,3,4])

dotProduct = np.dot(sentence1,sentence2)
norm1 = np.linalg.norm(sentence1) 
norm2 = np.linalg.norm(sentence2)

similarity = dotProduct / (norm1 * norm2 )

print("Similarity====>",similarity)


