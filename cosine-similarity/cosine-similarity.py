import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    ma=np.linalg.norm(a,ord=None,axis=None,keepdims=False)
    mb=np.linalg.norm(b,ord=None,axis=None,keepdims=False)
    if (ma==0) or (mb==0):
        return 0.0
    return np.dot(a,b)/np.multiply(ma,mb)