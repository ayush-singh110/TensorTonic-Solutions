def top_k_recommendations(scores: list, rated_indices: list, k: int) -> list:
    """
    Returns the highest-scoring unrated item indices.
    """
    l=[]
    for i in range(len(scores)):
        if i not in rated_indices:
            l.append([scores[i],i])
    l.sort(key=lambda x:x[0],reverse=True)
    ans=[]
    for i in range(k):
        ans.append(l[i][1])
        
    return ans