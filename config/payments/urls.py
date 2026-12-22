from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('', views.payment_list, name='payment_list'),
    path('status/', views.payment_status, name='payment_status'),
    path('<str:payment_id>/', views.payment_detail, name='payment_detail'),
]
