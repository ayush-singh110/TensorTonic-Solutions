import copy
def interaction_features(X: list) -> list:
    """
    Returns original features followed by unique pairwise products.
    """
    l=copy.deepcopy(X)
    for i in range(len(X)):
        for j in range(len(X[i])):
            ele=X[i][j]
            for k in range(j+1,len(X[i])):
                l[i].append(ele*X[i][k])
    return l
    