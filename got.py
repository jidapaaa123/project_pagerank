import os
import pandas as pd
from collections import defaultdict
import numpy as np

from myfuncs import print_header
from myfuncs import pagerank_taxation
from myfuncs import pagerank_standard

os.system('cls')
df = pd.read_csv("./GameOfThrones1.csv")
df = df[['Source', 'Target', 'weight']] # select only relevant columns

# # See all possible values of each column
# for col in df.columns:
#     print(f"{col}: {df[col].unique()}")

# targets["Source"] = (('Target1', 2), ('Target2', 30), ...)
targets = defaultdict(list)
allChars = []

for i, series in df.iterrows():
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


# Computing... with and without taxation!
BETA = 0.80
SURFER_STEPS = 500

print_header("COMPUTING")
v_tax = pagerank_taxation(steps=SURFER_STEPS, beta=BETA, adj_matrix=adj_matrix)
v_standard = pagerank_standard(steps=SURFER_STEPS, adj_matrix=adj_matrix)

# map the score to each column header
pagerank_scores_tax = pd.Series(v_tax, index=adj_matrix.columns)
pagerank_scores_standard = pd.Series(v_standard, index=adj_matrix.columns)

# sort it from largest to smallest
pagerank_scores_tax = pagerank_scores_tax.sort_values(ascending=False)
pagerank_scores_standard = pagerank_scores_standard.sort_values(ascending=False)


def print_results():
    """I just want to print this normally... but this helps me work with Jupyter Notebook I guess"""
    print_header("FINISHED_COMPUTING")
    print(f"Found {len(spider_traps)} spider traps: ")
    for trap in spider_traps:
        print(f"\tSize: {len(trap)} out of {len(allChars)} characters")
        print(trap)
    print("\nFound ", len(list(dead_ends)), " dead ends: ")
    for end in dead_ends:
        print(end)
    print(f"\nComputed after {SURFER_STEPS} steps, with beta={BETA} ")
    print("\nFrom Transition Matrix: ")
    print(adj_matrix)

    print_header("FINAL_REPORT:TAXATION")
    TOP_NUM = 10 # top n important people
    print(f"The {TOP_NUM} most important characters by this metric are, in order: ")
    print(pagerank_scores_tax.head(TOP_NUM))

    print_header("FINAL_REPORT:NO_TAXATION")
    TOP_NUM = 10 # top n important people
    print(f"The {TOP_NUM} most important characters by this metric are, in order: ")
    print(pagerank_scores_standard.head(TOP_NUM))

print_results()