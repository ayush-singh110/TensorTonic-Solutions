import numpy as np
from collections import Counter

def majority_classifier(y_train: list, X_test: list) -> np.ndarray:
    """
    Returns a one-dimensional NumPy array.
    """
    d=Counter(y_train)
    max_ele=max(d.values())
    ele=0
    for i in d.keys():
        if d[i]==max_ele:
            ele=i
            break
    return np.full(len(X_test),ele)