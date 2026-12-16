def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    
    precision=float(len(set(recommended[:k]) & set(relevant))/k)
    recall=float(len(set(recommended[:k]) & set(relevant))/len(relevant))
    return (precision,recall)