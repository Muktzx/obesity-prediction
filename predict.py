import joblib
import pandas as pd

model = joblib.load("naive_bayes_pipeline.pkl")

input_data = {
    "id": 0,
    "Gender": "Male",
    "Age": 22,
    "Height": 1.70,
    "Weight": 75,
    "family_history_with_overweight": "yes",
    "FAVC": "yes",
    "FCVC": 2,
    "NCP": 3,
    "CAEC": "Sometimes",
    "SMOKE": "no",
    "CH2O": 2,
    "SCC": "no",
    "FAF": 1,
    "TUE": 1,
    "CALC": "Sometimes",
    "MTRANS": "Public_Transportation"
}

df_input = pd.DataFrame([input_data])

prediction = model.predict(df_input)

print("🎯 HASIL PREDIKSI:", prediction[0])
