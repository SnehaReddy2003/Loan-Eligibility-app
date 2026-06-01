import dash
from dash import html, dcc, Input, Output

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Test Page"),
    html.Button("Test Button", id="test-btn"),
    html.Div(id="test-output")
])

@app.callback(
    Output("test-output", "children"),
    Input("test-btn", "n_clicks")
)
def test_callback(n_clicks):
    if n_clicks:
        return f"Button clicked {n_clicks} times!"
    return "Click the button"

if __name__ == '__main__':
    app.run(debug=True, port=8050)