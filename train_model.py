import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import os
import warnings
warnings.filterwarnings('ignore')

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score

# ---------------- DATA PATH ----------------
DATA_PATH = "loan_data.csv"
os.makedirs("artifacts", exist_ok=True)
os.makedirs("assets", exist_ok=True)

df = pd.read_csv(DATA_PATH)
print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# ---------------- DATA CLEANING ----------------
print("\n🔧 Data Cleaning...")
df['Gender'] = df['Gender'].fillna(df['Gender'].mode()[0])
df['Married'] = df['Married'].fillna(df['Married'].mode()[0])
df['Dependents'] = df['Dependents'].replace('3+', 3).fillna(0).astype(int)
df['Self_Employed'] = df['Self_Employed'].fillna(df['Self_Employed'].mode()[0])
df['LoanAmount'] = df['LoanAmount'].fillna(df['LoanAmount'].median())
df['Loan_Amount_Term'] = df['Loan_Amount_Term'].fillna(df['Loan_Amount_Term'].median())
df['Credit_History'] = df['Credit_History'].fillna(1)

# ---------------- FEATURE ENGINEERING ----------------
print("🔨 Feature Engineering...")
df['Total_Income'] = df['ApplicantIncome'] + df['CoapplicantIncome']
df['Total_Income_Log'] = np.log(df['Total_Income'] + 1)
df['LoanAmount_Log'] = np.log(df['LoanAmount'] + 1)
df['EMI_Ratio'] = df['LoanAmount'] / (df['Total_Income'] + 1)
df['Income_to_Loan_Ratio'] = df['Total_Income'] / (df['LoanAmount'] + 1)

# ---------------- ENCODING ----------------
encoders = {}
# REMOVED Gender and Married for ethical AI
categorical_cols = ['Education', 'Self_Employed', 'Property_Area', 'Loan_Status']
for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col].astype(str))
    encoders[col] = le

# ---------------- FEATURE SELECTION ----------------
# ETHICAL FEATURES (removed Gender and Married)
features = [
    'Dependents', 'Education', 'Self_Employed',
    'Credit_History', 'Property_Area', 'Loan_Amount_Term',
    'Total_Income_Log', 'LoanAmount_Log', 'EMI_Ratio'
]

X = df[features]
y = df['Loan_Status']

# ---------------- TRAIN/TEST SPLIT ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# ---------------- MODEL TRAINING ----------------
print("🤖 Training Fair Random Forest Model...")
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    class_weight='balanced'  # Handle imbalanced data
)
model.fit(X_train, y_train)

# ---------------- EVALUATION ----------------
y_pred = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)[:, 1]
accuracy = accuracy_score(y_test, y_pred)
roc_auc = roc_auc_score(y_test, y_pred_proba)

print("\n" + "="*60)
print("🤖 FAIR LOAN MODEL EVALUATION")
print("="*60)
print(f"📊 Accuracy: {accuracy * 100:.2f}%")
print(f"📈 ROC-AUC Score: {roc_auc:.3f}")
print(f"✅ Approved Rate in Test: {(y_test == 1).mean()*100:.1f}%")
print(f"❌ Rejected Rate in Test: {(y_test == 0).mean()*100:.1f}%")
print("\n📋 Classification Report:")
print(classification_report(y_test, y_pred, target_names=['Rejected', 'Approved']))

# Save accuracy and AUC
with open("artifacts/accuracy.txt", "w") as f:
    f.write(f"{accuracy * 100:.2f}")
with open("artifacts/roc_auc.txt", "w") as f:
    f.write(f"{roc_auc:.3f}")

# ---------------- SAVE MODEL & ENCODERS ----------------
joblib.dump(model, "artifacts/loan_model.pkl")
joblib.dump(encoders, "artifacts/encoders.pkl")
joblib.dump(features, "artifacts/features.pkl")
print("\n💾 Model saved to artifacts/")

# ---------------- FEATURE IMPORTANCE ----------------
feature_importance = pd.DataFrame({
    'Feature': features,
    'Importance': model.feature_importances_
}).sort_values('Importance', ascending=True)

plt.figure(figsize=(12, 8))
bars = plt.barh(feature_importance['Feature'], feature_importance['Importance'])
plt.title('🦾 Feature Importance in FAIR Loan Model', fontsize=18, fontweight='bold', pad=20)
plt.xlabel('Importance Score', fontsize=14)
plt.xlim(0, 0.4)

# Add value labels
for i, (value, feature) in enumerate(zip(feature_importance['Importance'], feature_importance['Feature'])):
    plt.text(value + 0.01, i, f'{value:.3f}', va='center', fontsize=12, fontweight='bold')

plt.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig("assets/feature_importance_fair.png", dpi=300, bbox_inches='tight')
plt.close()

print("📈 Visualization saved: assets/feature_importance_fair.png")

# ---------------- MODEL CARD ----------------
print("\n" + "="*60)
print("📋 ETHICAL MODEL CARD")
print("="*60)
print("✅ Biased Features Removed: Gender, Marital Status")
print("✅ Focus: Financial capability, not personal attributes")
print("✅ Class weights: Balanced to handle approval/rejection imbalance")
print("="*60)
print("✅ Training completed successfully!")