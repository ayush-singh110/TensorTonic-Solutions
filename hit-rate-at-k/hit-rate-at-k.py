def hit_rate_at_k(recommendations: list, ground_truth: list, k: int) -> float:
    """
    Returns the fraction of users with a relevant item in their first k recommendations.
    """
    summation=0
    for i in range(len(recommendations)):
        if len(set(recommendations[i][:k]) & set(ground_truth[i]))>0:
            summation=summation+1
        else:
            summation=summation+0
        
    if len(ground_truth)==0:
        return 0.0
    hitatk=summation/len(ground_truth)
    return hitatk