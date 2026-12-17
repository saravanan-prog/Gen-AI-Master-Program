
import numpy as np

numbers = np.array([55,10,65,45,55,85,85,-85,-10,-1])
addPulsten = numbers + 10
uniqueArr = np.unique(numbers)
posstiveArr = numbers[numbers > 0]
negativeArr = numbers[numbers < 0]
zeroNearst = numbers[np.argmin(np.abs(numbers))]

print(zeroNearst)

