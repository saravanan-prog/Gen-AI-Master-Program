import numpy as np

matrix = np.array(
    [
        [1,5,6,8],
        [5,4,8,9],
        [8,9,10,12]
    ]
)

additionMatrix   = matrix + 10
subractionMatrix = matrix - 2

print(matrix.shape)
print(f"""
Addition Matrix
---------------
{additionMatrix}

Subractio Matrix
---------------
{subractionMatrix}

""")