import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    d=dict()
    lst=[]
    for num in x:
        if num==0:
            lst.append(1.0-p)
        else:
            lst.append(p)
    d["pmf"]=lst
    d['mean']=p
    d['variance']=p*(1-p)
    return d
    
    