from django.urls import path
from . import views

app_name = 'adminpanel'

urlpatterns = [
    path('', views.dashboard, name='index'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('customers/', views.manage_customers, name='customers'),
    path('orders/', views.manage_orders, name='orders'),
    path('payments/', views.manage_payments, name='payments'),
    path('messages/', views.manage_messages, name='messages'),
]
