import numpy as np
import math

def geometric_pmf_mean(k: list, p: float) -> dict:
    """
    Returns a dictionary with pmf and mean.
    """
    # Write code here
    pmf=[]
    for i in k:
        pmf.append((math.pow(1-p,i-1))*p)
    return {"pmf":pmf,"mean":1/p}