import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    d={}
    result=[]
    for i in range(k+1):
        binomial=(math.comb(n,i))*(p**i)
        binomial*=((1-p)**(n-i))
        result.append(binomial)
    d['pmf']=float(result[-1])
    d['cdf']=float(sum(result))
    return d
        
        
    