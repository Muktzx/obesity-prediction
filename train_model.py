import pandas as pd
import joblib
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.naive_bayes import GaussianNB

print("📥 Load dataset...")
df = pd.read_csv("obesity_level.csv")

# TARGET
y = df["0be1dad"]

# FEATURES
X = df.drop(columns=["0be1dad"])

# 🔒 TENTUKAN MANUAL (INI KUNCI)
categorical_cols = [
    "Gender",
    "family_history_with_overweight",
    "FAVC",
    "CAEC",
    "SMOKE",
    "SCC",
    "CALC",
    "MTRANS"
]

numeric_cols = [
    "id",
    "Age",
    "Height",
    "Weight",
    "FCVC",
    "NCP",
    "CH2O",
    "FAF",
    "TUE"
]

# PREPROCESSOR (PASTI NUMERIK OUTPUT)
preprocess = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), categorical_cols),
        ("num", "passthrough", numeric_cols)
    ],
    remainder="drop"  # ❗ PENTING
)

pipeline = Pipeline([
    ("preprocess", preprocess),
    ("classifier", GaussianNB())
])

print("🚀 Training model...")
pipeline.fit(X, y)

joblib.dump(pipeline, "naive_bayes_pipeline.pkl")
print("✅ MODEL PIPELINE FIX DISIMPAN")
