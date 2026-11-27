# HOMEINTEL - Smart House Recommendation System

## Masalah yang diselesaikan

Menentukan perkiraan harga rumah tidak selalu mudah karena setiap rumah memiliki kondisi dan karakteristik yang berbeda.

HOMEINTEL dibuat untuk membantu pengguna memperkirakan harga rumah berdasarkan beberapa informasi, seperti kualitas rumah, luas bangunan, jumlah kamar tidur, dan fasilitas garasi.

Aplikasi ini juga memiliki fitur rekomendasi rumah berdasarkan kriteria yang dipilih pengguna.

## Dataset

- **Nama Dataset:** House Prices - Advanced Regression Techniques.
- **Sumber:** Kaggle.
- **Link:** https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data
- **Lisensi:** Mengikuti ketentuan penggunaan dataset pada Kaggle.
- **Jumlah Data:** 1.460 data rumah.
- **Target Prediksi:** SalePrice (harga jual rumah).

Dataset yang digunakan berisi data rumah di Ames, Iowa, Amerika Serikat. Harga menggunakan mata uang USD dan luas menggunakan satuan square feet (sq ft).

Fitur yang digunakan untuk prediksi:
1. OverallQual (kualitas rumah).
2. GrLivArea (luas bangunan).
3. GarageCars (kapasitas garasi).
4. TotalBsmtSF (luas basement).
5. FullBath (jumlah kamar mandi).
6. YearBuilt (tahun pembangunan).
7. LotArea (luas tanah).
8. BedroomAbvGr (jumlah kamar tidur).

## Metode

Metode Sistem Cerdas yang digunakan adalah **Random Forest Regression**.

Metode ini digunakan untuk memperkirakan harga rumah berdasarkan pola dari data yang sudah dipelajari oleh model.

Tahapan yang dilakukan:
1. Memasukkan dataset.
2. Memeriksa dan membersihkan data.
3. Memilih fitur yang digunakan untuk prediksi.
4. Membagi data menjadi data training dan testing.
5. Melatih model Random Forest Regression.
6. Menguji hasil prediksi.
7. Menyimpan model agar dapat digunakan pada aplikasi.

Aplikasi HOMEINTEL dibuat menggunakan Django dan memiliki beberapa fitur:
- Prediksi harga rumah.
- Rekomendasi rumah.
- Dashboard data rumah.
- Riwayat prediksi.

## Hasil & evaluasi

Hasil pengujian model Random Forest Regression adalah sebagai berikut:

| Metrik | Hasil |
|---|---:|
| MAE | 18.347,88 |
| RMSE | 28.633,93 |
| R² Score | 0,8931 |

Nilai R² sebesar 0,8931 menunjukkan bahwa model mampu menjelaskan sekitar 89,31% variasi harga rumah pada data pengujian.

Dari hasil tersebut, model dapat digunakan untuk membantu memperkirakan harga rumah berdasarkan data yang dimasukkan pengguna.

## Cara menjalankan

Berikut langkah-langkah untuk menjalankan aplikasi HOMEINTEL:

1. Pastikan Python sudah terinstal.
2. Buka folder proyek HOMEINTEL.
3. Buat virtual environment.

```bash
python -m venv venv
```

4. Aktifkan virtual environment pada Windows.

```powershell
.\venv\Scripts\Activate.ps1
```

5. Instal library yang dibutuhkan.

```bash
pip install django pandas numpy scikit-learn joblib
```

6. Jalankan migrasi database.

```bash
python manage.py migrate
```

7. Jalankan aplikasi Django.

```bash
python manage.py runserver
```

8. Buka browser dan masukkan alamat berikut:

```text
http://127.0.0.1:8000/
```

## Refleksi singkat

Melalui proyek HOMEINTEL, saya belajar menggunakan algoritma Random Forest Regression untuk memperkirakan harga rumah. Saya juga belajar mengolah dataset, membuat model Machine Learning, dan menghubungkannya dengan aplikasi Django.

Keterbatasan proyek ini adalah dataset yang digunakan berasal dari Ames, Iowa, Amerika Serikat sehingga hasil prediksinya belum tentu sesuai dengan harga rumah di Indonesia.

Ke depannya, aplikasi ini dapat dikembangkan menggunakan dataset rumah dari Indonesia agar hasil prediksinya lebih sesuai dengan kondisi pasar lokal.