# ==========================================
# HOMEINTEL
# MODEL PREDIKSI HARGA RUMAH
# INPUT MANUAL
# ==========================================

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Membaca dataset
df = pd.read_csv("dataset/train.csv")

# Memilih fitur utama
fitur = [
    "OverallQual",
    "GrLivArea",
    "GarageCars",
    "TotalBsmtSF",
    "FullBath",
    "YearBuilt",
    "LotArea",
    "BedroomAbvGr"
]

# Memisahkan fitur dan target
X = df[fitur]
y = df["SalePrice"]

# Membagi data training dan testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Membuat pipeline preprocessing dan model
model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("regressor", RandomForestRegressor(
        n_estimators=300,
        random_state=42,
        n_jobs=-1
    ))
])

# Melatih model
model.fit(X_train, y_train)

# Melakukan prediksi
y_pred = model.predict(X_test)

# Evaluasi model
mae = mean_absolute_error(y_test, y_pred)
rmse = mean_squared_error(y_test, y_pred) ** 0.5
r2 = r2_score(y_test, y_pred)

print("===== MODEL HOMEINTEL =====")
print("Jumlah data training:", len(X_train))
print("Jumlah data testing:", len(X_test))
print("Jumlah fitur:", len(fitur))

print("\n===== HASIL EVALUASI =====")
print("MAE :", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2  :", round(r2, 4))

# Menyimpan model
joblib.dump(model, "ml_model/model_harga_rumah_manual.pkl")

# Menyimpan daftar fitur
joblib.dump(fitur, "ml_model/fitur_input_manual.pkl")

print("\nModel input manual berhasil disimpan!")