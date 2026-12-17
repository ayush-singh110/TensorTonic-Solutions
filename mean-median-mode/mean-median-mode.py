from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x=np.asarray(x)
    freq=Counter(x)
    ans=max(freq.values())
    m=0
    for i in freq.keys():
        if freq[i]==ans:
            m=i
            break
    return {"mean":np.mean(x),"median":np.median(x),"mode":m}