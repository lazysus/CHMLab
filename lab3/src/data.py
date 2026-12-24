from pathlib import Path
import numpy as np
from sklearn.datasets import load_iris

root = Path(__file__).resolve().parents[1]
data = root / 'out' / 'data'
graphs = root / 'out' / 'graphs'

data.mkdir(parents=True, exist_ok=True)
graphs.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)

A = rng.normal(0, 1, 1000)
B = rng.uniform(-3, 3, 1000)
C = np.concatenate([
    rng.normal(-2, 0.5, 500),
    rng.normal(2, 0.5, 500)
])

rng.shuffle(C)

raw = load_iris(as_frame=True)
iris = raw.data.copy()

iris.columns = [
    'sepal_length',
    'sepal_width',
    'petal_length',
    'petal_width'
]

iris['species'] = [raw.target_names[i] for i in raw.target]
names = list(raw.target_names)

if __name__ == '__main__':
    np.savez(data / 'synthetic_samples.npz', A=A, B=B, C=C)
    iris.to_csv(data / 'iris.csv', index=False)

    print(iris.head())
    print(iris.shape)
    print(iris.dtypes)
    print(iris.isna().sum())
    print(iris['species'].value_counts())