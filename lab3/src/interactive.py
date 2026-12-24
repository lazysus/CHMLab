import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from data import A, B, C, iris, graphs

lo = min(A.min(), B.min(), C.min())
hi = max(A.max(), B.max(), C.max())

fig = make_subplots(rows=1, cols=3, subplot_titles=['A', 'B', 'C'])

for i, x in enumerate([A, B, C], 1):
    fig.add_trace(go.Histogram(x=x, xbins=dict(start=lo, end=hi, size=(hi - lo) / 20)), row=1, col=i)

    fig.add_vline(x=float(x.mean()), line_color='red', row=1, col=i)
    fig.add_vline(x=float(np.median(x)), line_color='green', row=1, col=i)

fig.update_layout(title='Synthetic samples', showlegend=False)
fig.update_xaxes(title_text='Value')
fig.update_yaxes(title_text='Number of observations')
fig.write_html(graphs / 'histograms_plotly.html')


fig = px.box(iris, x='species', y='petal_length', title='Petal length by species', labels={'petal_length': 'Petal length (cm)'})

fig.write_html(graphs / 'petal_boxplot_plotly.html')


fig = px.scatter(iris, x='petal_length', y='petal_width', color='species', title='Petal length and width', labels={'petal_length': 'Petal length (cm)', 'petal_width': 'Petal width (cm)'})

fig.write_html(graphs / 'petal_scatter_plotly.html')


corr = iris.iloc[:, :4].corr()

fig = px.imshow(corr, zmin=-1, zmax=1, color_continuous_scale='RdBu', text_auto='.2f', title='Pearson correlation')

fig.write_html(graphs / 'correlation_heatmap.html')