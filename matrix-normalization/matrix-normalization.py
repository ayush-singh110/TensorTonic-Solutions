import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    matrix=np.asarray(matrix,dtype=float)
    if norm_type=="l1":
        n=np.sum(np.abs(matrix),axis=axis,keepdims=True)
    elif norm_type=="l2":
        n=np.sqrt(np.sum(matrix**2,axis=axis,keepdims=True))
    else:
        n=np.max(np.abs(matrix),axis=axis,keepdims=True)
    n=np.where(n==0,1.0,n)
    return matrix/n