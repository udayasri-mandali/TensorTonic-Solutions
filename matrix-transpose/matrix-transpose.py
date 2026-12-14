import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    n=len(A)
    m=len(A[0])
    arr = np.array(A)
    result = np.empty((m, n), dtype=arr.dtype)
    for i in range(n):
        result[:, i] = arr[i, :]
    return result
                
            
