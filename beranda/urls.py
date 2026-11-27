from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('prediksi/', views.prediksi, name='prediksi'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('riwayat/', views.riwayat, name='riwayat'),
    path('rekomendasi/', views.rekomendasi, name='rekomendasi'),
]