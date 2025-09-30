import os
import pandas as pd
from collections import defaultdict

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

    if source not in allChars:
        allChars.append(source)
    if target not in allChars:
        allChars.append(target)

# check contents of dict "targets"
for key, value in targets.items():
    print(f"{key} speaks to...")
    for target in value:
        print(f"\t{target[0]}: {target[1]} times")
    print("=====================================================")

adj_matrix = pd.DataFrame(0.0, index=allChars, columns=allChars)

for key, value in targets.items():
    source = key
    totalWeight = sum(weight for _, weight in value)

    for target in value:
        adj_matrix.loc[target[0], source] = target[1] / totalWeight

print(adj_matrix)
        
        
