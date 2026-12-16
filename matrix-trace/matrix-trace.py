import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code he
    sum_num=0
    for i in range(len(A)):
        for j in range(len(A[0])):
            if i==j:
                sum_num+=A[i][j]
    return sum_num