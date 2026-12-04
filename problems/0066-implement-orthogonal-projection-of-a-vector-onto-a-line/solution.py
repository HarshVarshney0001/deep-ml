import numpy as np

def orthogonal_projection(v, L):
    V = np.array(v)
    L = np.array(L)

    return ((np.dot(V,L) / np.dot(L,L)) * L).tolist()