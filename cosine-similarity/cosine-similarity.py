import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here 
    a=np.array(a)
    b=np.array(b)
    norm_a=np.linalg.norm(a)
    norm_b=np.linalg.norm(b)
    dem=(norm_a*norm_b)
    if dem==0.0:
        return 0.0
    cosine=(np.dot(a,b))/(dem)
    return cosine