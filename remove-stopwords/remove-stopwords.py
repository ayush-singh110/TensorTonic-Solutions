def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    l=[]
    for i in tokens:
        if i not in stopwords:
            l.append(i)
    return l