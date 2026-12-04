import numpy as np

def compressed_row_sparse_matrix(dense_matrix):
    dense_matrix = np.array(dense_matrix)

    rows, cols = np.where(dense_matrix != 0)
    vals = dense_matrix[rows, cols]

    row_ptr = np.zeros(dense_matrix.shape[0] + 1, dtype=int)
    row_ptr[1:] = np.cumsum(np.bincount(rows, minlength=dense_matrix.shape[0]))

    return vals, cols, row_ptr