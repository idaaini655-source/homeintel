import joblib
import pandas as pd

from pathlib import Path
from django.shortcuts import render
from .models import RiwayatPrediksi


# Menentukan lokasi folder utama project
BASE_DIR = Path(__file__).resolve().parent.parent

# Memuat model Machine Learning
MODEL_PATH = BASE_DIR / "ml_model" / "model_harga_rumah_manual.pkl"

model = joblib.load(MODEL_PATH)


# Halaman utama
def home(request):
    return render(request, 'beranda/home.html')


# Halaman prediksi harga rumah
def prediksi(request):
    hasil_prediksi = None
    error = None

    if request.method == 'POST':
        try:
            data_rumah = {
                "OverallQual": int(request.POST.get("overall_qual")),
                "GrLivArea": float(request.POST.get("gr_liv_area")),
                "GarageCars": int(request.POST.get("garage_cars")),
                "TotalBsmtSF": float(request.POST.get("total_bsmt_sf")),
                "FullBath": int(request.POST.get("full_bath")),
                "YearBuilt": int(request.POST.get("year_built")),
                "LotArea": float(request.POST.get("lot_area")),
                "BedroomAbvGr": int(request.POST.get("bedroom_abv_gr"))
            }

            data_frame = pd.DataFrame([data_rumah])

            hasil = float(model.predict(data_frame)[0])

            # Menyimpan hasil prediksi ke database
            RiwayatPrediksi.objects.create(
                overall_qual=data_rumah["OverallQual"],
                gr_liv_area=data_rumah["GrLivArea"],
                garage_cars=data_rumah["GarageCars"],
                total_bsmt_sf=data_rumah["TotalBsmtSF"],
                full_bath=data_rumah["FullBath"],
                year_built=data_rumah["YearBuilt"],
                lot_area=data_rumah["LotArea"],
                bedroom_abv_gr=data_rumah["BedroomAbvGr"],
                hasil_prediksi=hasil
            )

            hasil_prediksi = f"${hasil:,.2f}"

        except (ValueError, TypeError):
            error = "Mohon masukkan data rumah dengan benar."

    return render(request, 'beranda/prediksi.html', {
        'hasil_prediksi': hasil_prediksi,
        'error': error
    })


# Dashboard Statistik HOMEINTEL
def dashboard(request):
    df = pd.read_csv(BASE_DIR / "dataset" / "train.csv")

    jumlah_rumah = len(df)
    rata_rata = df["SalePrice"].mean()
    harga_tertinggi = df["SalePrice"].max()
    harga_terendah = df["SalePrice"].min()

    # Grafik 1: Harga berdasarkan kualitas rumah
    kualitas = (
        df.groupby("OverallQual")["SalePrice"]
        .mean()
        .sort_index()
    )

    label_kualitas = [str(x) for x in kualitas.index]
    data_kualitas = [round(float(x), 2) for x in kualitas.values]

    # Grafik 2: Distribusi harga rumah
    batas_harga = [
        0, 100000, 200000, 300000,
        400000, 500000, float("inf")
    ]

    label_harga = [
        "< $100.000",
        "$100.000 - $200.000",
        "$200.000 - $300.000",
        "$300.000 - $400.000",
        "$400.000 - $500.000",
        "> $500.000"
    ]

    df["KategoriHarga"] = pd.cut(
        df["SalePrice"],
        bins=batas_harga,
        labels=label_harga,
        right=False
    )

    distribusi = df["KategoriHarga"].value_counts().reindex(
        label_harga, fill_value=0
    )

    context = {
        "jumlah_rumah": jumlah_rumah,
        "rata_rata": f"${rata_rata:,.2f}",
        "harga_tertinggi": f"${harga_tertinggi:,.2f}",
        "harga_terendah": f"${harga_terendah:,.2f}",
        "label_kualitas": label_kualitas,
        "data_kualitas": data_kualitas,
        "label_harga": label_harga,
        "data_distribusi": distribusi.tolist(),
    }

    return render(request, "beranda/dashboard.html", context)


# Halaman Riwayat Prediksi
def riwayat(request):
    daftar_riwayat = RiwayatPrediksi.objects.all()

    return render(request, 'beranda/riwayat.html', {
        'daftar_riwayat': daftar_riwayat
    })


# Fitur Rekomendasi Rumah
def rekomendasi(request):

    # Membaca dataset rumah
    df = pd.read_csv(BASE_DIR / "dataset" / "train.csv")

    hasil_rekomendasi = None
    error = None

    if request.method == 'POST':
        try:
            # Mengambil kriteria dari pengguna
            harga_min = float(request.POST.get("harga_min"))
            harga_max = float(request.POST.get("harga_max"))
            kualitas = int(request.POST.get("kualitas"))
            luas_bangunan = float(request.POST.get("luas_bangunan"))
            kamar_tidur = int(request.POST.get("kamar_tidur"))
            garasi = int(request.POST.get("garasi"))

            # Validasi input
            if harga_min < 0 or harga_max < harga_min:
                raise ValueError

            if not 1 <= kualitas <= 10:
                raise ValueError

            if luas_bangunan <= 0 or kamar_tidur < 0 or garasi < 0:
                raise ValueError

            # Menyaring rumah berdasarkan kriteria
            hasil = df[
                (df["SalePrice"] >= harga_min) &
                (df["SalePrice"] <= harga_max) &
                (df["OverallQual"] >= kualitas) &
                (df["GrLivArea"] >= luas_bangunan) &
                (df["BedroomAbvGr"] >= kamar_tidur) &
                (df["GarageCars"] >= garasi)
            ].copy()

            # Mengurutkan rumah berdasarkan kualitas
            hasil = hasil.sort_values(
                by=["OverallQual", "SalePrice"],
                ascending=[False, True]
            )

            # Mengambil maksimal 10 rumah
            hasil = hasil.head(10)

            # Mengambil informasi yang ditampilkan
            hasil_rekomendasi = hasil[
                [
                    "Neighborhood",
                    "OverallQual",
                    "GrLivArea",
                    "BedroomAbvGr",
                    "GarageCars",
                    "YearBuilt",
                    "SalePrice"
                ]
            ].to_dict(orient="records")

        except (ValueError, TypeError):
            error = "Mohon masukkan kriteria rekomendasi dengan benar."

    return render(request, "beranda/rekomendasi.html", {
        "hasil_rekomendasi": hasil_rekomendasi,
        "error": error
    })