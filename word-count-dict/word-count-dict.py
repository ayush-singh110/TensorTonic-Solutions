def word_count_dict(sentences: list) -> dict:
    """
    Returns a dictionary of token counts.
    """
    d=dict()
    for i in range(len(sentences)):
        for j in sentences[i]:
            d[j]=d.get(j,0)+1
    return d