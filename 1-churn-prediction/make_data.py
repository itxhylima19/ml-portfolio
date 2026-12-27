"""Creates a practice (synthetic) telecom customer dataset: customers.csv"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)          # same seed = same data every run
n = 5000

df = pd.DataFrame({
    "tenure_months": rng.integers(1, 73, n),
    "monthly_bill": rng.uniform(500, 6000, n).round(0),
    "support_calls": rng.poisson(1.5, n),
    "contract": rng.choice(["Monthly", "One year", "Two year"], n, p=[0.55, 0.25, 0.20]),
    "internet": rng.choice(["Fiber", "DSL", "None"], n, p=[0.45, 0.40, 0.15]),
})

# Rule behind the data: new, expensive, monthly-contract, complaining customers leave more often
score = (-0.8
         - 0.04 * df["tenure_months"]
         + 0.0004 * df["monthly_bill"]
         + 0.45 * df["support_calls"]
         + np.where(df["contract"] == "Monthly", 1.2, 0)
         - np.where(df["contract"] == "Two year", 0.8, 0))
probability = 1 / (1 + np.exp(-score))   # turn score into a 0-1 chance
df["churn"] = (rng.random(n) < probability).astype(int)

df.to_csv("customers.csv", index=False)
print(df.head())
print("Churn rate:", round(df["churn"].mean(), 3))
