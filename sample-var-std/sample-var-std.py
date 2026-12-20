import numpy as np
import math

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    n=len(x)
    mi=sum(x)
    m=mi/n
    var=0
    for i in x:
        var=var+math.pow(i-m,2)
    variance=var/(n-1)
    return {"variance":variance,"standard_deviation":math.sqrt(variance)}