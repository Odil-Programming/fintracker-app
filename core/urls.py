from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # ← Главная редиректит
    path('dashboard/', views.dashboard, name='dashboard'),  # ← Теперь /dashboard/
    path('history/', views.transactions_history, name='transactions_history'),
    path('export/', views.export_csv, name='export_csv'),
]
