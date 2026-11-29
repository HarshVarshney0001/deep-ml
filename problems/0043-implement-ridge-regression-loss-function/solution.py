import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    return (np.sum((y_true-X@w)**2))/len(y_true)+alpha*np.sum(w**2)
