import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    if isinstance(x, (int, float)):
        return float(1.0 / (1.0 + np.exp(-x)))
    
    # 2. For any list (1D or 2D nested), convert to a NumPy array first
    # so `-arr` works on every element instead of crashing on inner lists
    arr = np.array(x, dtype=float)
    return 1.0 / (1.0 + np.exp(-arr))