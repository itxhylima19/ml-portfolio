"""Trains 3 models, compares them and saves the best one."""
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("customers.csv")
X = df.drop(columns="churn")   # inputs
y = df["churn"]                # answer: 1 = customer left

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

# Numbers get scaled, text columns become 0/1 columns
prepare = ColumnTransformer([
    ("numbers", StandardScaler(), ["tenure_months", "monthly_bill", "support_calls"]),
    ("text", OneHotEncoder(), ["contract", "internet"]),
])

models = {
    "Logistic Regression": LogisticRegression(),
    "Decision Tree": DecisionTreeClassifier(max_depth=5, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=200, max_depth=8, random_state=42),
}

best_name, best_auc, best_model = None, 0, None
for name, model in models.items():
    pipe = Pipeline([("prepare", prepare), ("model", model)])
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    auc = roc_auc_score(y_test, pipe.predict_proba(X_test)[:, 1])
    print(f"{name:20s} accuracy={accuracy_score(y_test, pred):.3f} "
          f"f1={f1_score(y_test, pred):.3f} roc_auc={auc:.3f}")
    if auc > best_auc:
        best_name, best_auc, best_model = name, auc, pipe

joblib.dump(best_model, "model.joblib")
print("Saved best model:", best_name)
