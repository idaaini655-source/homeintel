# ==========================================
# HOMEINTEL
# PREDIKSI HARGA RUMAH DENGAN INPUT MANUAL
# ==========================================

import joblib
import pandas as pd

# Memuat model yang sudah dilatih
model = joblib.load("ml_model/model_harga_rumah_manual.pkl")

# Meminta input karakteristik rumah
print("===================================")
print("       HOMEINTEL")
print(" SISTEM PREDIKSI HARGA RUMAH")
print("===================================")

print("\nMasukkan karakteristik rumah berikut:\n")

overall_qual = int(input("Kualitas rumah (1-10): "))
gr_liv_area = float(input("Luas bangunan (sq ft): "))
garage_cars = int(input("Kapasitas garasi (jumlah mobil): "))
total_bsmt_sf = float(input("Luas basement (sq ft): "))
full_bath = int(input("Jumlah kamar mandi: "))
year_built = int(input("Tahun pembangunan rumah: "))
lot_area = float(input("Luas tanah (sq ft): "))
bedroom_abv_gr = int(input("Jumlah kamar tidur: "))

# Menyusun input menjadi DataFrame
data_rumah = pd.DataFrame([{
    "OverallQual": overall_qual,
    "GrLivArea": gr_liv_area,
    "GarageCars": garage_cars,
    "TotalBsmtSF": total_bsmt_sf,
    "FullBath": full_bath,
    "YearBuilt": year_built,
    "LotArea": lot_area,
    "BedroomAbvGr": bedroom_abv_gr
}])

# Melakukan prediksi
hasil_prediksi = model.predict(data_rumah)

# Menampilkan hasil
print("\n===================================")
print("       HASIL PREDIKSI")
print("===================================")
print("Perkiraan harga rumah: ${:,.2f}".format(hasil_prediksi[0]))
print("===================================")
print("\nPrediksi berhasil dilakukan!")