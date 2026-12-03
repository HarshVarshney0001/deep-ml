
import numpy as np

def gini_impurity(y):
    p_0=y.count(0)/len(y)
    p_1=y.count(1)/len(y)
    p_2=y.count(2)/len(y)
    return 1-(p_0)**2-(p_1)**2-(p_2)**2