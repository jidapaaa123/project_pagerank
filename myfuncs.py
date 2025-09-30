import numpy as np
import shutil

def print_header(name: str, delim: str='='):
    width = shutil.get_terminal_size().columns
    empty_space = width - len(name)
    empty_space_per_side = int(np.floor(empty_space / 2))
    print(delim*empty_space_per_side + name + delim*empty_space_per_side)

def pagerank_taxation(steps, beta, adj_matrix):
    transition_matrix = np.array(adj_matrix)
    n = len(adj_matrix.columns)
    v = np.full(n, 1/n)
    e = np.full(n, 1)

    for i in range(steps):
        v = beta*np.matmul(transition_matrix, v) + e*(1-beta)/n
        # print("[ "+ " ".join(f"{x:8.6f}" for x in v) + " ]")

    return v

def pagerank_standard(steps, adj_matrix):
    transition_matrix = np.array(adj_matrix)
    n = len(adj_matrix.columns)
    v = np.full(n, 1/n)

    for i in range(steps):
        v = np.matmul(transition_matrix, v)
        # print("[ "+ " ".join(f"{x:8.6f}" for x in v) + " ]")

    return v