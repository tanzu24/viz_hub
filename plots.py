import plotly.graph_objs as go
import plotly.offline as pyo

# Line chart
line_data = go.Scatter(x=[1, 2, 3, 4], y=[10, 15, 13, 17], mode='lines', name='Line Chart')
# Bar chart
bar_data = go.Bar(x=['A', 'B', 'C'], y=[20, 14, 23], name='Bar Chart')
# Scatter plot
scatter_data = go.Scatter(x=[5, 6, 7, 8], y=[12, 9, 15, 12], mode='markers', name='Scatter Plot')

fig = go.Figure(data=[line_data, bar_data, scatter_data])
fig.update_layout(title='Sample Plotly Graphs', xaxis_title='X Axis', yaxis_title='Y Axis')

# Show in browser
pyo.plot(fig, filename='plotly_graphs.html')