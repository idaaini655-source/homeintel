from django.db import models


class RiwayatPrediksi(models.Model):
    # Data rumah yang dimasukkan pengguna
    overall_qual = models.IntegerField()
    gr_liv_area = models.FloatField()
    garage_cars = models.IntegerField()
    total_bsmt_sf = models.FloatField()
    full_bath = models.IntegerField()
    year_built = models.IntegerField()
    lot_area = models.FloatField()
    bedroom_abv_gr = models.IntegerField()

    # Hasil prediksi
    hasil_prediksi = models.FloatField()

    # Waktu prediksi dilakukan
    tanggal_prediksi = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-tanggal_prediksi']

    def __str__(self):
        return f"Prediksi ${self.hasil_prediksi:,.2f}"