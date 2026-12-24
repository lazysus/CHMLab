import numpy as np
import pandas as pd
from data import A, B, C, iris, data, names

samples = {'A': A, 'B': B, 'C': C}

for col in iris.columns[:4]:
    samples[col] = iris[col]

rows = []

for name, x in samples.items():
    q1, q3 = np.quantile(x, [0.25, 0.75])

    rows.append([name, len(x), np.min(x), np.max(x), np.mean(x), np.median(x), np.std(x, ddof=1), q1, q3, np.max(x) - np.min(x), q3 - q1])

cols = ['feature', 'n', 'min', 'max', 'mean', 'median', 'std', 'Q0.25', 'Q0.75', 'range', 'IQR']

summary = pd.DataFrame(rows, columns=cols)

summary.to_csv(data / 'summary.csv', index=False, float_format='%.4f')

petal = iris.groupby('species')['petal_length'].agg(n='count', mean='mean', median='median', std='std')

petal.to_csv(data / 'petal_length_by_species.csv')

counts = iris['species'].value_counts().reindex(names)
counts.to_csv(data / 'species_counts.csv')

print(summary.to_string(index=False))
print(petal)

print(np.sort(A)[:5])
print(np.sort(A)[-5:])

print(summary.iloc[:3].sort_values('std').iloc[-1]['feature'])
print(summary.iloc[3:].sort_values('IQR').iloc[-1]['feature'])