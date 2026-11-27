# ==========================================
# HOMEINTEL
# PREPROCESSING DATASET
# ==========================================

import pandas as pd
from sklearn.impute import SimpleImputer

# Membaca dataset
df = pd.read_csv("dataset/train.csv")

# Menghapus kolom ID
df = df.drop(columns=["Id"])

# Memisahkan fitur dan target
X = df.drop(columns=["SalePrice"])
y = df["SalePrice"]

# Memisahkan kolom numerik dan kategori
kolom_numerik = X.select_dtypes(include=["number"]).columns
kolom_kategori = X.select_dtypes(exclude=["number"]).columns

# Mengisi data kosong numerik dengan median
imputer_numerik = SimpleImputer(strategy="median")
X[kolom_numerik] = imputer_numerik.fit_transform(
    X[kolom_numerik]
)

# Mengisi data kosong kategori dengan modus
imputer_kategori = SimpleImputer(strategy="most_frequent")
X[kolom_kategori] = imputer_kategori.fit_transform(
    X[kolom_kategori]
)

# Memeriksa hasil preprocessing
print("===== HASIL PREPROCESSING =====")
print("Jumlah data:", X.shape[0])
print("Jumlah fitur:", X.shape[1])
print("Jumlah target:", len(y))

print("\nTotal data kosong setelah preprocessing:")
print(X.isnull().sum().sum())

print("\nContoh data setelah preprocessing:")
print(X.head())

print("\nPreprocessing berhasil!")

# ==========================================
# ENCODING DATA KATEGORI
# ==========================================

# Mengubah data kategori menjadi angka
X_encoded = pd.get_dummies(
    X,
    columns=kolom_kategori,
    drop_first=True,
    dtype=int
)

# Menampilkan hasil encoding
print("\n===== HASIL ENCODING =====")
print("Jumlah fitur sebelum encoding:", X.shape[1])
print("Jumlah fitur setelah encoding:", X_encoded.shape[1])

print("\nContoh data setelah encoding:")
print(X_encoded.head())

print("\nJumlah data kosong setelah encoding:")
print(X_encoded.isnull().sum().sum())