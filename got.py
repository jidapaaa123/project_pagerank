import os
import pandas as pd
from collections import defaultdict
import numpy as np

os.system('cls')
df = pd.read_csv("./GameOfThrones1.csv")
df = df[['Source', 'Target', 'weight']] # select only relevant columns

# # See all possible values of each column
# for col in df.columns:
#     print(f"{col}: {df[col].unique()}")

# targets["Source"] = (('Target1', 2), ('Target2', 30), ...)
targets = defaultdict(list)
allChars = []

for i, series in df.head().iterrows():
    source = series['Source']
    target = series['Target']
    weight = series['weight']
    targets[source].append((target, weight))

    # NOTE: Because every link is undirected, a target is also a source of the same weight  
    if source not in targets[target]:
        targets[target].append((source, weight))

    if source not in allChars:
        allChars.append(source)
    if target not in allChars:
        allChars.append(target)

# # check contents of dict "targets"
# for key, value in targets.items():
#     print(f"{key} speaks to...")
#     for target in value:
#         print(f"\t{target[0]}: {target[1]} times")
#     print("=====================================================")


adj_matrix = pd.DataFrame(0.0, index=allChars, columns=allChars)

for key, value in targets.items():
    source = key
    totalWeight = sum(weight for _, weight in value)

    for target in value:
        adj_matrix.loc[target[0], source] = target[1] / totalWeight

        
# Detect Dead Ends: Incoming arrow but no outgoing arrow
    # Due to UNDIRECTED links, if it has an incoming arrow, it'll also have an outgoing arrow
    # So we'll look at columns where the totalweight is 0 ---- never mentioned, never talks 
dead_ends = adj_matrix.columns[(adj_matrix.sum(axis=0) == 0)]

# Detect Spider Traps
import networkx as nx

G = nx.from_pandas_adjacency(adj_matrix, create_using=nx.DiGraph)
spider_traps = []
# # Draw the graph
# import matplotlib.pyplot as plt
# pos = nx.kamada_kawai_layout(G)
# plt.figure(figsize=(6, 6))
# nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=2000, arrowstyle='->', arrowsize=20)
# plt.show()

for scc in nx.strongly_connected_components(G):
    outgoing = set()        # outgoing arrows from this scc
    for node in scc:
        outgoing |= set(G.successors(node)) - scc   # collect outgoing arrows not part of the scc's insides
    if not outgoing:
        spider_traps.append(scc)     # ALL outgoing arrows are WITHIN the scc


# TAXATION TIME
BETA = 0.80
SURFER_STEPS = 500

transition_matrix = np.array(adj_matrix)
n = len(allChars)
v = np.full(n, 1/n)
e = np.full(n, 1)

for i in range(SURFER_STEPS):
    v = BETA*np.matmul(transition_matrix, v) + e*(1-BETA)/n
    print("[ "+ " ".join(f"{x:8.6f}" for x in v) + " ]")

import shutil
width = shutil.get_terminal_size().columns
empty_space = width - len("REPORT")
empty_space_per_side = int(np.floor(empty_space / 2))
print('='*empty_space_per_side + "REPORT" + '='*empty_space_per_side)
print(f"Found {len(spider_traps)} spider traps")
print("Found ", len(list(dead_ends)), " dead ends")
print(f"Computed after {SURFER_STEPS} steps, with beta={BETA} ")
print("[ "+ " ".join(f"{x:8.6f}" for x in v) + " ]")
