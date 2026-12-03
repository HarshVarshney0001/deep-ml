import numpy as np

def recall(y_true, y_pred):
    lst=np.where(y_true==1)[0].tolist()
    sum1=0
    for i in lst:
        if y_pred[i]==1:
            sum1=sum1+1
    return 0 if sum1/np.sum(y_true)
