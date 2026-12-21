import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    l=[]
    for i in x:
        if (i==0):
            l.append(1-p)
        else:
            l.append(p)
    return {"pmf":l,"mean":p,"variance":p*(1-p)}