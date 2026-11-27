# ==========================================
# HOMEINTEL
# Analisis Awal Dataset Harga Rumah
# ==========================================

import pandas as pd

# Membaca dataset
df = pd.read_csv("dataset/train.csv")

# 1. Menampilkan informasi dataset
print("\n===== INFORMASI DATASET =====")
print("Jumlah baris dan kolom:", df.shape)

# 2. Menampilkan lima data pertama
print("\n===== LIMA DATA PERTAMA =====")
print(df.head())

# 3. Memeriksa tipe data
print("\n===== TIPE DATA =====")
print(df.dtypes)

# 4. Memeriksa data kosong
print("\n===== JUMLAH DATA KOSONG =====")
print(df.isnull().sum().sort_values(ascending=False).head(15))

# 5. Statistik harga rumah
print("\n===== STATISTIK HARGA RUMAH =====")
print(df["SalePrice"].describe())