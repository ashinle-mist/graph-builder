# plotly for graph visuals, pandas for csv handling,
# and questionary for the questions
import plotly.express as px
import pandas as pd
import questionary as qy

# csv handling
def is_csv(file):
    return file.endswith('.csv') or "Make sure the file ends with .csv"

file_name = qy.path(
    "What is the path to your csv file? (file name if in the same directory)",
    validate=is_csv
).ask()

data_frame = pd.read_csv(file_name)
columns = data_frame.columns.tolist()

# x and y axis
x_axis = qy.select(
    "What should the x-axis be?",
    columns).ask()

y_axis = qy.select(
    "What should the y-axis be?",
    columns).ask()

# graph construction
graph_type = qy.select(
    "What should the graph type be?",
    choices=[
        'bar', 'line', 'area', 'scatter', 'funnel',
    ]).ask()

title = qy.text("What should the title of the graph be?").ask()

# getattr to pass in the graphType string as a method
graph_function = getattr(px, graph_type)

fig = graph_function(
    data_frame,
    x = f'{x_axis}',
    y = f'{y_axis}',
    title = f'{title}',
)
fig.show()