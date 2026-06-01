from dash import Input, Output, State, no_update
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import joblib
import numpy as np
import os
from dash import html, dcc
import json

# Load data
DATA_PATH = "loan_data.csv"
df = pd.read_csv(DATA_PATH)

# Check if model exists
model_loaded = False
encoders = None
model = None
features = None

try:
    if os.path.exists("artifacts/loan_model.pkl"):
        model = joblib.load("artifacts/loan_model.pkl")
        encoders = joblib.load("artifacts/encoders.pkl")
        features = joblib.load("artifacts/features.pkl")
        model_loaded = True
        print("✅ Fair model loaded successfully")
        print(f"📊 Features used: {features}")
    else:
        print("⚠️ Model not found. Please train the fair model first.")
        print("Run: python train_model.py")
except Exception as e:
    print(f"⚠️ Error loading model: {e}")

def register_callbacks(app):
    
    # Input Preview Callback - FIXED SYNTAX
    @app.callback(
        Output("input-preview", "children"),
        [Input("education", "value"),
         Input("self_employed", "value"),
         Input("dependents", "value"),
         Input("property_area", "value"),
         Input("applicant_income", "value"),
         Input("coapplicant_income", "value"),
         Input("loan_amount", "value"),
         Input("loan_term", "value"),
         Input("credit_history", "value")]
    )
    def update_input_preview(education, self_employed, dependents, property_area,
                           applicant_income, coapplicant_income, loan_amount, 
                           loan_term, credit_history):
        
        try:
            # Safely convert inputs with defaults
            dependents = int(dependents) if dependents is not None else 0
            applicant_income = float(applicant_income) if applicant_income is not None else 50000
            coapplicant_income = float(coapplicant_income) if coapplicant_income is not None else 0
            loan_amount = float(loan_amount) if loan_amount is not None else 500000
            loan_term = int(loan_term) if loan_term is not None else 360
            
            # Calculate metrics safely
            total_income = applicant_income + coapplicant_income
            emi_ratio = (loan_amount / (total_income + 1)) if total_income > 0 else 0
            monthly_installment = (loan_amount / loan_term) if loan_term > 0 else 0
            
            # Create the preview content
            return html.Div([
                html.Div([
                    html.H4("Financial Summary", className="preview-subtitle"),
                    html.Table([
                        html.Tr([html.Td("Total Monthly Income:"), html.Td(f"₹{total_income:,.0f}", className="preview-value")]),
                        html.Tr([html.Td("Loan Amount:"), html.Td(f"₹{loan_amount:,.0f}", className="preview-value")]),
                        html.Tr([html.Td("EMI Ratio:"), html.Td(f"{emi_ratio:.2f}", 
                             className="preview-value " + ("good" if emi_ratio < 0.4 else "warning" if emi_ratio < 0.6 else "bad"))]),
                        html.Tr([html.Td("Monthly Installment:"), html.Td(f"₹{monthly_installment:,.0f}", className="preview-value")]),
                        html.Tr([html.Td("Credit History:"), html.Td("✅ Good" if credit_history == 1 else "❌ Bad", 
                             className="preview-value")]),
                    ], className="preview-table")
                ], className="preview-summary"),
                
                html.Div([
                    html.H4("Key Indicators", className="preview-subtitle"),
                    html.Div([
                        html.Div([
                            html.Span("📊", className="indicator-icon"),
                            html.Div([
                                html.Span("EMI Ratio", className="indicator-label"),
                                html.Div([
                                    html.Div(className="indicator-bar", style={
                                        "width": f"{min(emi_ratio * 100, 100)}%",
                                        "background": "#4ECDC4" if emi_ratio < 0.4 else "#FFA500" if emi_ratio < 0.6 else "#FF6B6B"
                                    })
                                ], className="indicator-track")
                            ], className="indicator-content")
                        ], className="indicator-item"),
                        
                        html.Div([
                            html.Span("💰", className="indicator-icon"),
                            html.Div([
                                html.Span("Income Stability", className="indicator-label"),
                                html.Div([
                                    html.Div(className="indicator-bar", style={
                                        "width": "80%" if self_employed == "No" else "60%",
                                        "background": "#4ECDC4" if self_employed == "No" else "#FFA500"
                                    })
                                ], className="indicator-track")
                            ], className="indicator-content")
                        ], className="indicator-item"),
                        
                        html.Div([
                            html.Span("🏡", className="indicator-icon"),
                            html.Div([
                                html.Span("Property Area", className="indicator-label"),
                                html.Div([
                                    html.Div(className="indicator-bar", style={
                                        "width": "90%" if property_area == "Urban" else "70%" if property_area == "Semiurban" else "50%",
                                        "background": "#4ECDC4" if property_area == "Urban" else "#FFA500" if property_area == "Semiurban" else "#FF6B6B"
                                    })
                                ], className="indicator-track")
                            ], className="indicator-content")
                        ], className="indicator-item"),
                    ], className="indicators-grid")
                ], className="preview-indicators")
            ])
        
        except Exception as e:
            print(f"Error in update_input_preview: {e}")
            import traceback
            traceback.print_exc()
            
            # Return a simple error message
            return html.Div([
                html.H4("Preview Unavailable", className="preview-subtitle"),
                html.P("Please fill in all required fields correctly."),
                html.P(f"Error: {str(e)}", style={"color": "#FF6B6B"})
            ])
    
    # Clear Form Callback - FIXED SYNTAX
    @app.callback(
        [Output("education", "value"),
         Output("self_employed", "value"),
         Output("dependents", "value"),
         Output("property_area", "value"),
         Output("applicant_income", "value"),
         Output("coapplicant_income", "value"),
         Output("loan_amount", "value"),
         Output("loan_term", "value"),
         Output("credit_history", "value")],
        Input("clear-btn", "n_clicks"),
        prevent_initial_call=True
    )
    def clear_form(n_clicks):
        if n_clicks:
            # Reset to default values
            return ["Graduate", "No", 0, "Urban", 50000, 0, 500000, 360, 1]
        return [no_update] * 9
    
    # Quick Test Callbacks - FIXED SYNTAX
    @app.callback(
        [Output("education", "value", allow_duplicate=True),
         Output("self_employed", "value", allow_duplicate=True),
         Output("dependents", "value", allow_duplicate=True),
         Output("property_area", "value", allow_duplicate=True),
         Output("applicant_income", "value", allow_duplicate=True),
         Output("coapplicant_income", "value", allow_duplicate=True),
         Output("loan_amount", "value", allow_duplicate=True),
         Output("loan_term", "value", allow_duplicate=True),
         Output("credit_history", "value", allow_duplicate=True)],
        [Input("test-approve-btn", "n_clicks"),
         Input("test-reject-btn", "n_clicks"),
         Input("test-borderline-btn", "n_clicks")],
        prevent_initial_call=True
    )
    def quick_test(approve_clicks, reject_clicks, borderline_clicks):
        from dash import callback_context
        ctx = callback_context
        if not ctx.triggered:
            return [no_update] * 9
        
        button_id = ctx.triggered[0]['prop_id'].split('.')[0]
        
        if button_id == "test-approve-btn":
            # High approval probability case
            return ["Graduate", "No", 1, "Urban", 80000, 20000, 500000, 360, 1]
        elif button_id == "test-reject-btn":
            # High rejection probability case
            return ["Not Graduate", "Yes", 4, "Rural", 20000, 0, 1000000, 120, 0]
        elif button_id == "test-borderline-btn":
            # Borderline case
            return ["Graduate", "No", 2, "Semiurban", 50000, 10000, 800000, 240, 1]
        
        return [no_update] * 9
    
    # Enhanced Prediction Callback with Gauge - FIXED SYNTAX
    @app.callback(
        [Output("prediction-output", "children"),
         Output("probability-gauge", "children")],
        Input("predict-btn", "n_clicks"),
        [State("education", "value"),
         State("self_employed", "value"),
         State("dependents", "value"),
         State("property_area", "value"),
         State("applicant_income", "value"),
         State("coapplicant_income", "value"),
         State("loan_amount", "value"),
         State("loan_term", "value"),
         State("credit_history", "value")],
        prevent_initial_call=True
    )
    def predict_loan(n_clicks, education, self_employed, dependents, property_area,
                    applicant_income, coapplicant_income, loan_amount, 
                    loan_term, credit_history):
        
        if not n_clicks:
            return html.P("Click 'Predict Eligibility' to see results", className="placeholder-text"), ""
        
        print(f"🔍 Prediction requested - Click #{n_clicks}")
        
        try:
            if not model_loaded:
                error_msg = html.Div([
                    html.H3("⚠️ Model Not Loaded", className="error-title"),
                    html.P("Please train the fair model first:"),
                    html.P("python train_model.py", className="code-text")
                ])
                return error_msg, ""
            
            # Convert inputs
            dependents = int(dependents) if dependents is not None else 0
            applicant_income = float(applicant_income) if applicant_income is not None else 50000
            coapplicant_income = float(coapplicant_income) if coapplicant_income is not None else 0
            loan_amount = float(loan_amount) if loan_amount is not None else 500000
            loan_term = int(loan_term) if loan_term is not None else 360
            credit_history = int(credit_history) if credit_history is not None else 1
            
            # Encode categorical variables
            education_encoded = encoders["Education"].transform([education])[0] if education in encoders["Education"].classes_ else 1
            self_employed_encoded = encoders["Self_Employed"].transform([self_employed])[0] if self_employed in encoders["Self_Employed"].classes_ else 0
            property_area_encoded = encoders["Property_Area"].transform([property_area])[0] if property_area in encoders["Property_Area"].classes_ else 2
            
            # Calculate features
            total_income = applicant_income + coapplicant_income
            total_income_log = np.log(total_income + 1)
            loan_amount_log = np.log(loan_amount + 1)
            emi_ratio = loan_amount / (total_income + 1) if total_income > 0 else 0
            
            # Prepare input array (matches training features)
            input_data = [
                dependents,
                education_encoded,
                self_employed_encoded,
                credit_history,
                property_area_encoded,
                loan_term,
                total_income_log,
                loan_amount_log,
                emi_ratio
            ]
            
            # Make prediction
            prediction = model.predict([input_data])[0]
            proba = model.predict_proba([input_data])[0]
            approval_prob = proba[1] * 100
            
            # Create gauge chart
            gauge_fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=approval_prob,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "Approval Probability", 'font': {'size': 20}},
                gauge={
                    'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
                    'bar': {'color': "#4ECDC4" if approval_prob >= 50 else "#FF6B6B"},
                    'steps': [
                        {'range': [0, 30], 'color': "#FF6B6B"},
                        {'range': [30, 70], 'color': "#FFA500"},
                        {'range': [70, 100], 'color': "#4ECDC4"}
                    ],
                    'threshold': {
                        'line': {'color': "black", 'width': 4},
                        'thickness': 0.75,
                        'value': 50
                    }
                }
            ))
            
            gauge_fig.update_layout(
                height=250,
                margin=dict(l=20, r=20, t=30, b=10),
                paper_bgcolor='rgba(0,0,0,0)',
                font={'family': "Arial, sans-serif"}
            )
            
            gauge = dcc.Graph(
                figure=gauge_fig,
                config={'displayModeBar': False},
                className="probability-gauge"
            )
            
            # Create result display
            if prediction == 1:  # Approved
                result = html.Div([
                    html.Div([
                        html.H2("✅ LOAN APPROVED", className="result-title approved"),
                        html.P(f"High chance of approval with {approval_prob:.1f}% probability", className="result-subtitle"),
                        
                        html.Div([
                            html.H4("🎉 Strengths:", className="factors-title"),
                            html.Ul([
                                html.Li(f"✓ Good credit history") if credit_history == 1 else None,
                                html.Li(f"✓ Healthy EMI ratio: {emi_ratio:.2f}") if emi_ratio < 0.6 else None,
                                html.Li(f"✓ Stable employment") if self_employed == "No" else None,
                                html.Li(f"✓ Manageable dependents: {dependents}") if dependents < 3 else None,
                                html.Li(f"✓ Urban property advantage") if property_area == "Urban" else None
                            ], className="factors-list")
                        ], className="strengths-box"),
                        
                        html.Div([
                            html.H4("📋 Next Steps:", className="steps-title"),
                            html.Ol([
                                html.Li("Contact your preferred bank with this assessment"),
                                html.Li("Prepare required documents: ID proof, income proof, property papers"),
                                html.Li("Complete KYC formalities"),
                                html.Li("Await final bank approval (usually 3-7 working days)")
                            ], className="steps-list")
                        ], className="steps-box")
                    ], className="result-content")
                ], className="result-container approved")
                
            else:  # Rejected
                result = html.Div([
                    html.Div([
                        html.H2("❌ LOAN REJECTED", className="result-title rejected"),
                        html.P(f"Low approval probability: {approval_prob:.1f}%", className="result-subtitle"),
                        
                        html.Div([
                            html.H4("📊 Areas for Improvement:", className="factors-title"),
                            html.Ul([
                                html.Li(f"✗ Credit history needs improvement") if credit_history == 0 else None,
                                html.Li(f"✗ EMI ratio too high: {emi_ratio:.2f}") if emi_ratio > 0.4 else None,
                                html.Li(f"✗ Consider reducing loan amount") if emi_ratio > 0.6 else None,
                                html.Li(f"✗ Increase income or add co-applicant") if total_income < 50000 else None,
                                html.Li(f"✗ Self-employment may need additional documentation") if self_employed == "Yes" else None
                            ], className="factors-list")
                        ], className="improvements-box"),
                        
                        html.Div([
                            html.H4("💡 Action Plan:", className="steps-title"),
                            html.Ol([
                                html.Li("Improve credit score: Pay existing debts on time"),
                                html.Li("Reduce requested loan amount or increase loan term"),
                                html.Li("Add a co-applicant with stable income"),
                                html.Li("Provide additional collateral or security"),
                                html.Li("Reapply after 6 months with improved financials")
                            ], className="steps-list")
                        ], className="action-box")
                    ], className="result-content")
                ], className="result-container rejected")
            
            return result, gauge
            
        except Exception as e:
            print(f"❌ Prediction error: {e}")
            import traceback
            traceback.print_exc()
            
            error_msg = html.Div([
                html.H3("⚠️ Prediction Error", className="error-title"),
                html.P(f"Error: {str(e)}"),
                html.P("Please check your inputs and try again.")
            ])
            return error_msg, ""
    
    # Enhanced Graph Callback - FIXED SYNTAX
    @app.callback(
        [Output("dynamic-graph", "figure"),
         Output("graph-insights", "children"),
         Output("dataset-stats", "children")],
        Input("graph-type", "value")
    )
    def update_graph_with_insights(graph_type):
        insights = ""
        stats = ""
        
        try:
            # Calculate dataset statistics
            total_applications = len(df)
            if 'Loan_Status' in df.columns:
                if df['Loan_Status'].dtype == 'object':
                    approved_count = (df['Loan_Status'] == 'Y').sum()
                else:
                    approved_count = (df['Loan_Status'] == 1).sum()
                approval_rate = (approved_count / total_applications) * 100
                
                stats = html.Div([
                    html.Div([
                        html.H4("📈 Overall Statistics"),
                        html.Table([
                            html.Tr([html.Td("Total Applications:"), html.Td(f"{total_applications:,}")]),
                            html.Tr([html.Td("Approved:"), html.Td(f"{approved_count:,}")]),
                            html.Tr([html.Td("Rejected:"), html.Td(f"{total_applications - approved_count:,}")]),
                            html.Tr([html.Td("Approval Rate:"), html.Td(f"{approval_rate:.1f}%")]),
                            html.Tr([html.Td("Avg. Income:"), html.Td(f"₹{df['ApplicantIncome'].mean():,.0f}")]),
                            html.Tr([html.Td("Avg. Loan Amount:"), html.Td(f"₹{df['LoanAmount'].mean():,.0f}")]),
                        ], className="stats-table")
                    ], className="stats-card"),
                    
                    html.Div([
                        html.H4("⚖️ Fair AI Features"),
                        html.P("Our model uses only financial capability indicators:"),
                        html.Ul([
                            html.Li("✅ Credit History"),
                            html.Li("✅ Income Level"),
                            html.Li("✅ EMI Ratio"),
                            html.Li("✅ Employment Type"),
                            html.Li("✅ Education Level"),
                            html.Li("✅ Property Area"),
                            html.Li("🚫 NO Gender bias"),
                            html.Li("🚫 NO Marital status bias")
                        ], className="features-list")
                    ], className="fair-features-card")
                ], className="stats-content")
            
            if graph_type == "credit_count":
                # Enhanced credit history visualization
                fig = make_subplots(
                    rows=1, cols=2,
                    subplot_titles=("Credit History Distribution", "Approval Rates by Credit History"),
                    specs=[[{"type": "pie"}, {"type": "bar"}]]
                )
                
                # Pie chart
                credit_counts = df['Credit_History'].value_counts()
                fig.add_trace(
                    go.Pie(
                        labels=['Good Credit', 'Bad Credit'],
                        values=credit_counts.values,
                        marker=dict(colors=['#4ECDC4', '#FF6B6B']),
                        hole=0.4,
                        textinfo='percent+label'
                    ),
                    row=1, col=1
                )
                
                # Bar chart with approval rates
                good_credit = df[df['Credit_History'] == 1]
                bad_credit = df[df['Credit_History'] == 0]
                
                good_approved = (good_credit['Loan_Status'] == 1).sum() if 'Loan_Status' in good_credit.columns else 0
                bad_approved = (bad_credit['Loan_Status'] == 1).sum() if 'Loan_Status' in bad_credit.columns else 0
                
                good_rate = (good_approved/len(good_credit)*100) if len(good_credit) > 0 else 0
                bad_rate = (bad_approved/len(bad_credit)*100) if len(bad_credit) > 0 else 0
                
                fig.add_trace(
                    go.Bar(
                        x=['Good Credit', 'Bad Credit'],
                        y=[good_rate, bad_rate],
                        marker_color=['#4ECDC4', '#FF6B6B'],
                        text=[f"{good_rate:.1f}%", f"{bad_rate:.1f}%"],
                        textposition='auto'
                    ),
                    row=1, col=2
                )
                
                fig.update_layout(
                    title_text="Impact of Credit History on Loan Approval",
                    showlegend=True,
                    height=500
                )
                
                insights = html.Div([
                    html.H4("💳 Credit History Insights"),
                    html.P("✅ Applicants with good credit history have significantly higher approval rates"),
                    html.P("📊 In our dataset:"),
                    html.Ul([
                        html.Li(f"Good credit applicants: {len(good_credit):,}"),
                        html.Li(f"Bad credit applicants: {len(bad_credit):,}"),
                        html.Li(f"Good credit approval rate: {good_rate:.1f}%"),
                        html.Li(f"Bad credit approval rate: {bad_rate:.1f}%")
                    ]),
                    html.P("💡 Maintain a good credit score by paying bills on time and keeping credit utilization low.")
                ])
                
            elif graph_type == "feature_importance":
                # Feature importance from trained model
                if model_loaded and hasattr(model, 'feature_importances_'):
                    importance_df = pd.DataFrame({
                        'Feature': features,
                        'Importance': model.feature_importances_
                    }).sort_values('Importance', ascending=True)
                    
                    # Map feature names to readable labels
                    feature_labels = {
                        'Dependents': 'Number of Dependents',
                        'Education': 'Education Level',
                        'Self_Employed': 'Employment Type',
                        'Credit_History': 'Credit History',
                        'Property_Area': 'Property Area',
                        'Loan_Amount_Term': 'Loan Term',
                        'Total_Income_Log': 'Total Income',
                        'LoanAmount_Log': 'Loan Amount',
                        'EMI_Ratio': 'EMI Ratio'
                    }
                    
                    importance_df['Feature_Label'] = importance_df['Feature'].map(feature_labels)
                    
                    fig = px.bar(
                        importance_df,
                        x='Importance',
                        y='Feature_Label',
                        orientation='h',
                        title="Feature Importance in Fair Loan Model",
                        color='Importance',
                        color_continuous_scale='Viridis',
                        text_auto='.3f'
                    )
                    
                    top_feature = importance_df.iloc[-1]['Feature_Label']
                    top_importance = importance_df.iloc[-1]['Importance'] * 100
                    
                    insights = html.Div([
                        html.H4("🎯 Decision Factors Ranking"),
                        html.P(f"🏆 Most Important: {top_feature} ({top_importance:.1f}%)"),
                        html.P("📊 Our fair model focuses on:"),
                        html.Ol([
                            html.Li("Financial capability indicators"),
                            html.Li("Repayment capacity metrics"),
                            html.Li("Risk assessment factors"),
                            html.Li("No personal attributes")
                        ]),
                        html.P("⚖️ Note: Gender and marital status have 0% importance in our fair model.")
                    ])
                else:
                    fig = go.Figure()
                    fig.update_layout(
                        title="Model not trained or feature importance not available",
                        height=500
                    )
                    insights = html.P("Please train the model first to see feature importance.")
            
            elif graph_type == "fair_comparison":
                # Compare biased vs fair model (simulated)
                fig = make_subplots(rows=1, cols=2, subplot_titles=("Biased Model", "Fair Model"))
                
                # Simulated feature importance for biased model
                biased_features = ['Gender', 'Married', 'Credit_History', 'Income', 'EMI_Ratio']
                biased_importance = [0.25, 0.15, 0.30, 0.20, 0.10]
                
                # Fair model importance (from actual model or simulated)
                fair_features = ['Credit_History', 'Income', 'EMI_Ratio', 'Education', 'Employment']
                if model_loaded:
                    fair_importance = list(model.feature_importances_)[:5]
                    fair_importance = [i/sum(fair_importance) for i in fair_importance] if sum(fair_importance) > 0 else [0.2, 0.2, 0.2, 0.2, 0.2]
                else:
                    fair_importance = [0.35, 0.25, 0.20, 0.12, 0.08]
                
                fig.add_trace(
                    go.Bar(
                        x=biased_importance,
                        y=biased_features,
                        orientation='h',
                        marker_color=['#FF6B6B', '#FF6B6B', '#4ECDC4', '#4ECDC4', '#4ECDC4']
                    ),
                    row=1, col=1
                )
                
                fig.add_trace(
                    go.Bar(
                        x=fair_importance,
                        y=fair_features,
                        orientation='h',
                        marker_color=['#4ECDC4', '#4ECDC4', '#4ECDC4', '#4ECDC4', '#4ECDC4']
                    ),
                    row=1, col=2
                )
                
                fig.update_layout(
                    title_text="⚖️ Biased vs Fair Model Comparison",
                    showlegend=False,
                    height=500
                )
                
                insights = html.Div([
                    html.H4("⚖️ Ethical AI Comparison"),
                    html.Div([
                        html.Div([
                            html.H5("❌ Biased Model:"),
                            html.Ul([
                                html.Li("Considers gender (25% weight)"),
                                html.Li("Considers marital status (15% weight)"),
                                html.Li("Can discriminate unfairly"),
                                html.Li("Violates ethical guidelines")
                            ], className="biased-list")
                        ], className="comparison-column"),
                        
                        html.Div([
                            html.H5("✅ Fair Model:"),
                            html.Ul([
                                html.Li("No gender consideration (0%)"),
                                html.Li("No marital status (0%)"),
                                html.Li("Focuses on financial capability"),
                                html.Li("Ethical and unbiased")
                            ], className="fair-list")
                        ], className="comparison-column")
                    ], className="comparison-container"),
                    html.P("💡 Our model ensures equal opportunity for all applicants regardless of personal attributes.")
                ])
            
            else:
                # Default: Income vs Loan Amount
                if all(col in df.columns for col in ['ApplicantIncome', 'LoanAmount', 'Loan_Status']):
                    # Create a copy for safety
                    plot_df = df.copy()
                    
                    # Map Loan_Status for better colors
                    if plot_df['Loan_Status'].dtype == 'object':
                        color_map = {'Y': 'Approved', 'N': 'Rejected'}
                        plot_df['Status_Label'] = plot_df['Loan_Status'].map(color_map)
                        color_col = 'Status_Label'
                        color_discrete_map = {'Approved': '#4ECDC4', 'Rejected': '#FF6B6B'}
                    else:
                        color_col = 'Loan_Status'
                        color_discrete_map = {1: '#4ECDC4', 0: '#FF6B6B'}
                    
                    fig = px.scatter(
                        plot_df,
                        x='ApplicantIncome',
                        y='LoanAmount',
                        color=color_col,
                        title="Applicant Income vs Loan Amount",
                        color_discrete_map=color_discrete_map,
                        hover_data=['Credit_History', 'Dependents'] if 'Credit_History' in plot_df.columns else None,
                        size_max=15
                    )
                    
                    insights = html.Div([
                        html.H4("📊 Income-Loan Relationship"),
                        html.P("✅ Higher income → Higher loan amount approval"),
                        html.P("📈 Trend shows positive correlation"),
                        html.P("💡 Maintain income > 20x EMI for better chances")
                    ])
                else:
                    fig = go.Figure()
                    fig.update_layout(
                        title="Required columns not found",
                        height=500
                    )
                    insights = html.P("Need ApplicantIncome and LoanAmount columns in dataset")
        
        except Exception as e:
            print(f"Error in graph callback: {e}")
            fig = go.Figure()
            fig.update_layout(
                title="Error generating graph",
                height=500
            )
            insights = html.P(f"Error: {str(e)}")
        
        # Apply consistent styling
        fig.update_layout(
            template="plotly_white",
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Arial, sans-serif", size=12),
            margin=dict(l=20, r=20, t=50, b=20),
            height=500
        )
        
        return fig, insights, stats