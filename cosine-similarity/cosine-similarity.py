import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    dot_product=0
    for i,j in zip(a,b):
        dot_product+=i*j
    a_norm=0
    b_norm=0
    for num in a:
        a_norm+=num*num
    for num in b:
        b_norm+=num*num
    anorm=math.sqrt(a_norm)
    bnorm=math.sqrt(b_norm)
    try:
        return dot_product/(anorm*bnorm)
    except ZeroDivisionError as ze:
        return 0.0