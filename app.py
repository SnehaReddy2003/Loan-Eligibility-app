import dash
from dash import html, dcc
from dash.dependencies import Input, Output, State  # FIXED IMPORT
from loan_dashboard_layouts import home_layout, predict_layout, graph_layout
from loan_dashboard_callbacks import register_callbacks

# Initialize app
app = dash.Dash(
    __name__,
    suppress_callback_exceptions=True,
    meta_tags=[
        {"name": "viewport", "content": "width=device-width, initial-scale=1"}
    ]
)

# Add CSS configuration - ADD THIS
app.css.config.serve_locally = True

server = app.server

# Custom sidebar
sidebar = html.Div([
    html.Div([
        html.H2("🏦 LoanAI", className="logo"),
        html.P("Smart Loan Prediction", className="logo-subtitle")
    ], className="logo-container"),
    
    html.Hr(className="sidebar-divider"),
    
    dcc.Link(
        html.Button([
            html.Span("🏠", className="icon-home"),
            " Dashboard"
        ], className="nav-btn"),
        href="/",
        id="home-link"
    ),
    
    dcc.Link(
        html.Button([
            html.Span("🧮", className="icon-calc"),
            " Loan Prediction"
        ], className="nav-btn"),
        href="/predict",
        id="predict-link"
    ),
    
    dcc.Link(
        html.Button([
            html.Span("📊", className="icon-chart"),
            " Data Insights"
        ], className="nav-btn"),
        href="/graph",
        id="graph-link"
    ),
    
    dcc.Link(
        html.Button([
            html.Span("ℹ️", className="icon-info"),
            " About"
        ], className="nav-btn"),
        href="/about",
        id="about-link"
    ),
    
    html.Hr(className="sidebar-divider"),
    
    html.Div([
        html.P("Model Status:", className="status-label"),
        html.Div([
            html.Span("●", className="status-dot"),
            html.Span("Active", className="status-text")
        ], className="status-indicator"),
        html.Small("Last Updated: Today", className="status-time")
    ], className="status-container")
], className="sidebar")

# Main content area
content = html.Div(id="page-content", className="content")

app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    sidebar,
    content
], className="app-container")

# Navigation callback - FIXED IMPORTS
@app.callback(
    Output("page-content", "children"),
    Input("url", "pathname")
)
def display_page(pathname):
    if pathname == "/":
        return home_layout
    elif pathname == "/predict":
        return predict_layout
    elif pathname == "/graph":
        return graph_layout
    elif pathname == "/about":
        return html.Div([
            html.H2("About LoanAI", className="page-title"),
            html.P("Advanced ML-powered loan eligibility prediction system", className="page-subtitle"),
            
            html.Div([
                html.Div([
                    html.H4("🎯 Our Mission"),
                    html.P("To make loan application process transparent and data-driven."),
                    html.P("Using AI to provide instant, fair loan eligibility assessments.")
                ], className="info-section"),
                
                html.Div([
                    html.H4("🤖 Technology Stack"),
                    html.Ul([
                        html.Li("Machine Learning: Random Forest Classifier"),
                        html.Li("Backend: Python, Scikit-learn, Dash"),
                        html.Li("Frontend: Plotly, Custom CSS"),
                        html.Li("Deployment: Flask Server")
                    ])
                ], className="info-section"),
                
                html.Div([
                    html.H4("📊 Data Privacy"),
                    html.P("• No personal data is stored"),
                    html.P("• All calculations are done locally"),
                    html.P("• Model trained on anonymized data")
                ], className="info-section")
            ], className="content-grid")
        ], className="about-page")
    else:
        return home_layout

# Register all callbacks from the callbacks file
register_callbacks(app)

if __name__ == '__main__':
    print("🚀 Starting Loan Eligibility Prediction System...")
    print("🌐 Dashboard available at: http://localhost:8050")
    print("📊 Press Ctrl+C to stop the server")
    app.run(debug=True, port=8050)