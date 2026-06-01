from dash import html, dcc
import os

# Read accuracy
accuracy = "Model Not Trained"
roc_auc = "N/A"
if os.path.exists("artifacts/accuracy.txt"):
    with open("artifacts/accuracy.txt") as f:
        accuracy = f.read().strip()
if os.path.exists("artifacts/roc_auc.txt"):
    with open("artifacts/roc_auc.txt") as f:
        roc_auc = f.read().strip()

def stat_card(title, value, icon, color="primary", subtitle=""):
    colors = {
        "primary": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
        "success": "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)",
        "warning": "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)",
        "info": "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)",
        "ethical": "linear-gradient(135deg, #fa709a 0%, #fee140 100%)"
    }
    
    return html.Div([
        html.Div([
            html.Div(icon, className="card-icon"),
            html.H3(value, className="card-value"),
            html.P(title, className="card-title"),
            html.P(subtitle, className="card-subtitle") if subtitle else None
        ], className="card-content")
    ], className="stat-card", style={"background": colors.get(color, colors["primary"])})

# Home Layout
home_layout = html.Div([
    html.Div([
        html.H1("🏦 Fair Loan Eligibility Predictor", className="main-title"),
        html.P("Ethical AI-powered loan approval system using Machine Learning", className="subtitle"),
        html.Div([
            html.Span("⚖️", className="badge-icon"),
            html.Span("Gender & Marital Status BIAS REMOVED", className="badge-text")
        ], className="ethical-badge")
    ], className="header-container"),
    
    html.Div([
        stat_card("Model Accuracy", f"{accuracy}%", "🎯", "primary", "Higher is better"),
        stat_card("ROC-AUC Score", f"{roc_auc}", "📈", "success", "Discrimination power"),
        stat_card("Prediction Type", "Binary", "🤖", "warning", "Approved/Rejected"),
        stat_card("Total Features", "9", "📊", "info", "Bias-free features"),
        stat_card("Ethical Status", "ACTIVE", "⚖️", "ethical", "Fair AI Model")
    ], className="card-grid"),
    
    html.Div([
        html.Div([
            html.H3("🔄 How It Works", className="section-title"),
            html.Div([
                html.Div([
                    html.Div([
                        html.Span("1", className="step-number"),
                        html.Div([
                            html.H4("Enter Financial Details"),
                            html.P("Provide your income, loan requirements, and credit history.")
                        ], className="step-content")
                    ], className="step-item"),
                    
                    html.Div([
                        html.Span("2", className="step-number"),
                        html.Div([
                            html.H4("Fair AI Analysis"),
                            html.P("Our bias-free model evaluates based on financial capability only.")
                        ], className="step-content")
                    ], className="step-item"),
                    
                    html.Div([
                        html.Span("3", className="step-number"),
                        html.Div([
                            html.H4("Get Transparent Result"),
                            html.P("Receive approval decision with probability and clear reasons.")
                        ], className="step-content")
                    ], className="step-item"),
                    
                    html.Div([
                        html.Span("4", className="step-number"),
                        html.Div([
                            html.H4("Improve Your Score"),
                            html.P("Get personalized recommendations to improve eligibility.")
                        ], className="step-content")
                    ], className="step-item")
                ], className="steps-container")
            ], className="section-content")
        ], className="info-section"),
        
        html.Div([
            html.H3("🎯 Key Decision Factors", className="section-title"),
            html.Div([
                html.Div([
                    html.Span("1", className="factor-rank"),
                    html.Div([
                        html.H5("Credit History"),
                        html.P("Most important factor - past repayment behavior"),
                        html.Div(className="factor-bar", style={"width": "90%"})
                    ], className="factor-content")
                ], className="factor-item"),
                
                html.Div([
                    html.Span("2", className="factor-rank"),
                    html.Div([
                        html.H5("EMI Ratio"),
                        html.P("Loan amount vs income ratio (lower is better)"),
                        html.Div(className="factor-bar", style={"width": "75%"})
                    ], className="factor-content")
                ], className="factor-item"),
                
                html.Div([
                    html.Span("3", className="factor-rank"),
                    html.Div([
                        html.H5("Total Income"),
                        html.P("Stable income indicates repayment capacity"),
                        html.Div(className="factor-bar", style={"width": "65%"})
                    ], className="factor-content")
                ], className="factor-item"),
                
                html.Div([
                    html.Span("4", className="factor-rank"),
                    html.Div([
                        html.H5("Property Area"),
                        html.P("Urban areas have better employment opportunities"),
                        html.Div(className="factor-bar", style={"width": "40%"})
                    ], className="factor-content")
                ], className="factor-item")
            ], className="factors-container")
        ], className="info-section")
    ], className="content-grid"),
    
    html.Div([
        html.H3("⚖️ Our Ethical Commitment", className="section-title"),
        html.Div([
            html.Div([
                html.Span("🚫", className="commitment-icon"),
                html.H4("No Gender Bias"),
                html.P("We don't consider gender in loan decisions")
            ], className="commitment-item"),
            
            html.Div([
                html.Span("🚫", className="commitment-icon"),
                html.H4("No Marital Bias"),
                html.P("Marital status doesn't affect your eligibility")
            ], className="commitment-item"),
            
            html.Div([
                html.Span("🔒", className="commitment-icon"),
                html.H4("Data Privacy"),
                html.P("We don't store your personal information")
            ], className="commitment-item"),
            
            html.Div([
                html.Span("📊", className="commitment-icon"),
                html.H4("Transparent AI"),
                html.P("Clear explanations for every decision")
            ], className="commitment-item")
        ], className="commitments-grid")
    ], className="ethical-section")
])

# Prediction Layout
predict_layout = html.Div([
    html.Div([
        html.H2("📝 Loan Eligibility Prediction", className="page-title"),
        html.P("Fill in your financial details for fair loan assessment", className="page-subtitle"),
        html.Div([
            html.Span("⚖️", className="badge-icon"),
            html.Span("Gender & Marital Status NOT considered", className="badge-text")
        ], className="ethical-badge-small")
    ], className="page-header"),
    
    html.Div([
        # Left Panel - Form
        html.Div([
            html.Div([
                html.H3("💰 Financial Information", className="form-section-title"),
                html.P("We only consider financial capability factors", className="form-section-subtitle"),
                
                html.Div([
                    html.Div([
                        html.Label("Education Level *", className="form-label"),
                        html.Div([
                            html.Span("🎓", className="input-icon"),
                            dcc.Dropdown(
                                id="education",
                                options=[
                                    {"label": "Graduate", "value": "Graduate"},
                                    {"label": "Not Graduate", "value": "Not Graduate"}
                                ],
                                value="Graduate",
                                className="dropdown",
                                clearable=False
                            )
                        ], className="input-with-icon")
                    ], className="form-group"),
                    
                    html.Div([
                        html.Label("Self Employed *", className="form-label"),
                        html.Div([
                            html.Span("💼", className="input-icon"),
                            dcc.Dropdown(
                                id="self_employed",
                                options=[
                                    {"label": "Yes", "value": "Yes"},
                                    {"label": "No", "value": "No"}
                                ],
                                value="No",
                                className="dropdown",
                                clearable=False
                            )
                        ], className="input-with-icon")
                    ], className="form-group"),
                ], className="form-row"),
                
                html.Div([
                    html.Label("Number of Dependents *", className="form-label"),
                    dcc.Slider(
                        id="dependents",
                        min=0,
                        max=5,
                        step=1,
                        value=0,
                        marks={i: {"label": str(i), "style": {"font-weight": "bold"}} for i in range(6)},
                        className="slider"
                    ),
                    html.Div([
                        html.Span("👨‍👩‍👧‍👦", className="slider-icon"),
                        html.Small("People financially dependent on you", className="form-help")
                    ], className="slider-info")
                ], className="form-group"),
                
                html.Div([
                    html.Label("Property Area *", className="form-label"),
                    html.Div([
                        html.Span("🏡", className="input-icon"),
                        dcc.Dropdown(
                            id="property_area",
                            options=[
                                {"label": "Urban", "value": "Urban"},
                                {"label": "Semiurban", "value": "Semiurban"},
                                {"label": "Rural", "value": "Rural"}
                            ],
                            value="Urban",
                            className="dropdown",
                            clearable=False
                        )
                    ], className="input-with-icon")
                ], className="form-group"),
                
            ], className="form-section"),
            
            html.Div([
                html.H3("💳 Income & Loan Details", className="form-section-title"),
                
                html.Div([
                    html.Div([
                        html.Label("Applicant Monthly Income (₹) *", className="form-label"),
                        html.Div([
                            html.Span("💰", className="input-icon"),
                            dcc.Input(
                                id="applicant_income",
                                type="number",
                                min=0,
                                step=1000,
                                value=50000,
                                className="form-input"
                            )
                        ], className="input-with-icon"),
                        html.Small("Your monthly income in INR", className="form-help")
                    ], className="form-group"),
                    
                    html.Div([
                        html.Label("Co-applicant Income (₹)", className="form-label"),
                        html.Div([
                            html.Span("👥", className="input-icon"),
                            dcc.Input(
                                id="coapplicant_income",
                                type="number",
                                min=0,
                                step=1000,
                                value=0,
                                className="form-input"
                            )
                        ], className="input-with-icon"),
                        html.Small("Monthly income of co-applicant (if any)", className="form-help")
                    ], className="form-group"),
                ], className="form-row"),
                
                html.Div([
                    html.Label("Loan Amount (₹) *", className="form-label"),
                    html.Div([
                        html.Span("🏦", className="input-icon"),
                        dcc.Input(
                            id="loan_amount",
                            type="number",
                            min=1000,
                            step=10000,
                            value=500000,
                            className="form-input"
                        )
                    ], className="input-with-icon"),
                    html.Small("Amount you wish to borrow", className="form-help")
                ], className="form-group"),
                
                html.Div([
                    html.Label("Loan Term (Months) *", className="form-label"),
                    html.Div([
                        html.Span("📅", className="input-icon"),
                        dcc.Dropdown(
                            id="loan_term",
                            options=[
                                {"label": "1 Year (12 Months)", "value": 12},
                                {"label": "3 Years (36 Months)", "value": 36},
                                {"label": "5 Years (60 Months)", "value": 60},
                                {"label": "10 Years (120 Months)", "value": 120},
                                {"label": "15 Years (180 Months)", "value": 180},
                                {"label": "20 Years (240 Months)", "value": 240},
                                {"label": "30 Years (360 Months)", "value": 360}
                            ],
                            value=360,
                            className="dropdown",
                            clearable=False
                        )
                    ], className="input-with-icon")
                ], className="form-group"),
                
                html.Div([
                    html.Label("Credit History *", className="form-label"),
                    dcc.RadioItems(
                        id="credit_history",
                        options=[
                            {"label": html.Span(["✅ Good Credit (No defaults)"], className="radio-label"), "value": 1},
                            {"label": html.Span(["❌ Bad Credit (Past defaults)"], className="radio-label"), "value": 0}
                        ],
                        value=1,
                        className="radio-items",
                        labelClassName="radio-label-container"
                    )
                ], className="form-group"),
                
            ], className="form-section"),
            
        ], className="form-container"),
        
        # Right Panel - Preview & Results
        html.Div([
            html.Div([
                html.H3("📋 Input Summary", className="preview-title"),
                html.Div(id="input-preview", className="preview-content"),
                html.Div([
                    html.Button(
                        "🧹 Clear Form",
                        id="clear-btn",
                        n_clicks=0,
                        className="clear-button"
                    ),
                    html.Button(
                        "🔍 Predict Eligibility",
                        id="predict-btn",
                        n_clicks=0,
                        className="predict-button"
                    )
                ], className="button-group")
            ], className="preview-section"),
            
            html.Div([
                html.H3("🎯 Prediction Result", className="result-title"),
                html.Div(id="prediction-output", className="prediction-container"),
                html.Div(id="probability-gauge", className="probability-container")
            ], className="result-section")
        ], className="results-container")
    ], className="dual-panel-container"),
    
    # Quick Test Buttons
    html.Div([
        html.H4("🚀 Quick Test Scenarios:", className="quick-test-title"),
        html.Div([
            html.Button(
                "✅ Test Approval Case",
                id="test-approve-btn",
                className="quick-test-btn approve-test"
            ),
            html.Button(
                "❌ Test Rejection Case",
                id="test-reject-btn",
                className="quick-test-btn reject-test"
            ),
            html.Button(
                "📊 Test Borderline Case",
                id="test-borderline-btn",
                className="quick-test-btn borderline-test"
            )
        ], className="quick-test-buttons")
    ], className="quick-test-container")
])

# Graph Explorer Layout
graph_layout = html.Div([
    html.Div([
        html.H2("📊 Data Insights Explorer", className="page-title"),
        html.P("Interactive visualizations to understand fair loan approval patterns", className="page-subtitle")
    ], className="page-header"),
    
    html.Div([
        html.Div([
            html.H3("Select Visualization", className="section-title"),
            dcc.Dropdown(
                id="graph-type",
                options=[
                    {"label": "📈 Income vs Loan Amount", "value": "income_vs_loan"},
                    {"label": "📊 Credit History Impact", "value": "credit_count"},
                    {"label": "📉 Loan Status Distribution", "value": "loan_dist"},
                    {"label": "🔥 Feature Correlation", "value": "correlation"},
                    {"label": "🏆 Feature Importance", "value": "feature_importance"},
                    {"label": "📋 EMI Ratio Analysis", "value": "emi_analysis"},
                    {"label": "⚖️ Fair Model Comparison", "value": "fair_comparison"}
                ],
                value="income_vs_loan",
                className="graph-dropdown",
                clearable=False
            )
        ], className="graph-controls"),
        
        html.Div([
            dcc.Loading(
                id="loading-graph",
                type="circle",
                color="#667eea",
                children=[
                    dcc.Graph(id="dynamic-graph", className="main-graph"),
                    html.Div(id="graph-details", className="graph-details")
                ]
            )
        ], className="graph-display"),
        
        html.Div([
            html.H3("📝 Key Insights", className="section-title"),
            html.Div(id="graph-insights", className="insights-box")
        ], className="insights-container")
    ], className="graph-content"),
    
    html.Div([
        html.H3("📊 Dataset Statistics", className="section-title"),
        html.Div(id="dataset-stats", className="stats-container")
    ], className="stats-section")
])