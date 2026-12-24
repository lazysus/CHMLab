import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from data import iris, rng, data, graphs

x = iris[iris.species == 'setosa'].petal_length.to_numpy()

rows = []

for i in range(1000):
    sample = rng.choice(x, size=len(x), replace=True)
    rows.append([sample.mean(), np.median(sample)])

result = pd.DataFrame(rows, columns=['mean', 'median'])

result.to_csv(data / 'bootstrap_results.csv', index=False)

fig, axes = plt.subplots(1, 2, figsize=(10, 4))

for ax, col, orig in zip(axes, ['mean', 'median'], [x.mean(), np.median(x)]):
    ax.hist(result[col], bins=25, color='steelblue')
    ax.axvline(orig, color='red', label=f'Original: {orig:.3f}')
    ax.set(title=col, xlabel=col, ylabel='Replicates')
    ax.legend()

plt.tight_layout()
plt.savefig(graphs / 'bootstrap.png', dpi=160)
plt.close()

print(x.mean(), np.median(x))
print(result.std())