import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    mean=sum(x)/len(x)
    sum_squared_dev=sum((val-mean)**2 for val in x)
    d=dict()
    d["variance"]=sum_squared_dev/(len(x)-1)
    d["standard_deviation"]=math.sqrt(d["variance"])
    return d