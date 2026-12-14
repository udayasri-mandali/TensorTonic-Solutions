from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    d=dict()
    # Write code here
    d["mean"]=sum(x)/len(x)
    sorted_x=sorted(x)
    n=len(x)
    if n%2!=0:
        d["median"]=sorted_x[n//2]
    else:
        d['median']=(sorted_x[n//2-1]+sorted_x[n//2])/2
        
    
    counts=Counter(x)
    max_freq=max(counts.values())
    mode_val=min(k for k,v in counts.items() if v==max_freq)
    d['mode']=mode_val
    return d
    