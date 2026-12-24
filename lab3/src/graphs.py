import numpy as np
import matplotlib.pyplot as plt
from data import A, B, C, iris, data, graphs, names


def save(name):
    plt.tight_layout()
    plt.savefig(graphs / name, dpi=160)
    plt.close()


edges = np.linspace(min(A.min(), B.min(), C.min()), max(A.max(), B.max(), C.max()), 21)

fig, axes = plt.subplots(1, 3, figsize=(13, 3.8), sharey=True)

for ax, name, x in zip(axes, ['A', 'B', 'C'], [A, B, C]):
    ax.hist(x, bins=edges, color='steelblue', edgecolor='white')
    ax.axvline(x.mean(), color='red', label='mean')
    ax.axvline(np.median(x), color='green', linestyle='--', label='median')
    ax.set(title=f'Sample {name}', xlabel='Value')

axes[0].set_ylabel('Number of observations')
axes[0].legend()
fig.suptitle('Synthetic samples')
save('histograms_matplotlib.png')


fig, axes = plt.subplots(1, 3, figsize=(12, 3.5), sharex=True, sharey=True)

for ax, n in zip(axes, [5, 15, 40]):
    ax.hist(C, bins=n, color='orange', edgecolor='white')
    ax.set(title=f'{n} bins', xlabel='Value')

axes[0].set_ylabel('Number of observations')
fig.suptitle('Sample C: effect of histogram bin count')
save('C_bin_comparison.png')


colors = ['steelblue', 'orange', 'green']
counts = iris.species.value_counts().reindex(names)

fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.bar(names, counts, color=colors)

ax.bar_label(bars, labels=[f'{n} ({n / len(iris):.1%})' for n in counts])

ax.set(title='Iris observations by species', xlabel='Species', ylabel='Plants', ylim=(0, 60))

save('species_counts.png')


groups = [iris[iris.species == name] for name in names]

fig, ax = plt.subplots(figsize=(7, 4))

ax.boxplot([g.petal_length for g in groups], tick_labels=names, whis=1.5)

ax.set(title='Petal length by species', ylabel='Petal length (cm)')

save('petal_boxplot_matplotlib.png')


fig, ax = plt.subplots(figsize=(7, 5))

for name, g, color in zip(names, groups, colors):
    ax.scatter(g.petal_length, g.petal_width, color=color, label=name)

ax.set(
    title='Petal length and width',
    xlabel='Petal length (cm)',
    ylabel='Petal width (cm)'
)

ax.legend()
save('petal_scatter_matplotlib.png')


corr = iris.iloc[:, :4].corr()
corr.to_csv(data / 'correlation.csv')

fig, ax = plt.subplots(figsize=(6, 5))
im = ax.imshow(corr, cmap='RdBu', vmin=-1, vmax=1)

ax.set_xticks(range(4), corr.columns, rotation=30, ha='right')
ax.set_yticks(range(4), corr.columns)

for i in range(4):
    for j in range(4):
        r = corr.iloc[i, j]
        color = 'white' if abs(r) > 0.65 else 'black'
        ax.text(j, i, f'{r:.2f}', ha='center', color=color)

fig.colorbar(im, ax=ax)
ax.set_title('Pearson correlation')
save('correlation_heatmap.png')

print(corr)

best = 0

for i in range(4):
    for j in range(i + 1, 4):
        r = corr.iloc[i, j]

        if abs(r) > abs(best):
            best = r
            pair = (corr.columns[i], corr.columns[j])

print(pair, best)

def ecdf(x):
    values, counts = np.unique(x, return_counts=True)
    return (np.r_[values[0] - 0.1, values], np.r_[0, np.cumsum(counts) / len(x)])


fig, ax = plt.subplots(figsize=(8, 5))

for name, x in zip(['A', 'B', 'C'], [A, B, C]):
    xs, ys = ecdf(x)
    ax.step(xs, ys, where='post', label=name)
    ax.axvline(np.median(x), linestyle=':', color=ax.lines[-1].get_color())

ax.axhline(0.5, color='gray', linestyle='--')
ax.set(title='Empirical CDF: synthetic samples', xlabel='Value', ylabel='Cumulative fraction')

ax.legend()
save('ecdf_synthetic.png')


fig, ax = plt.subplots(figsize=(8, 5))

for name, g, color in zip(names, groups, colors):
    x = g.petal_length
    xs, ys = ecdf(x)

    ax.step(np.r_[xs, 7.1], np.r_[ys, 1], where='post', label=name, color=color)

    ax.axvline(x.median(), linestyle=':', color=color)
    print(name, (x <= 4).mean())

ax.axhline(0.5, color='gray', linestyle='--')
ax.axvline(4, color='black', linestyle='--', label='4 cm')

ax.set(title='Empirical CDF: Iris', xlabel='Petal length (cm)', ylabel='Cumulative fraction')

ax.legend()
save('ecdf_iris.png')