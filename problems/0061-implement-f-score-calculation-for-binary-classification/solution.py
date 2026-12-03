import numpy as np

def f_score(y_true, y_pred, beta):
    TP=np.sum((y_pred==1)&(y_true==1))
    FP=np.sum((y_pred==1)&(y_true==0))
    FN=np.sum((y_pred==0)&(y_true==1))
    P=TP/(TP+FP)
    R=TP/(TP+FN)
    return round((1 + beta**2) * ((P * R) / (beta**2 * P + R)),3)
