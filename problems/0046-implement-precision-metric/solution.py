import numpy as np
def precision(y_true, y_pred):
    lst=np.where(y_pred==1)[0].tolist()
    sum1=0
    for i in lst:
        if y_pred[i]==y_true[i]:
            sum1=sum1+1
    return 0 if np.sum(y_pred)==0 else sum1/np.sum(y_pred)
