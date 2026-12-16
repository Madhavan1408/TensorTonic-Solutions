import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    x=np.array(A)
    rows,cols=x.shape
    result=np.zeros((cols,rows),dtype=int)
    for i in range(rows):
        for j in range(cols):
            result[j][i]=x[i][j]
    return result