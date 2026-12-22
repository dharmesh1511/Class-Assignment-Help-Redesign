from django.urls import path
from . import views

app_name = 'contact'

urlpatterns = [
    path('', views.contact_us, name='contact_us'),
    path('messages/', views.message_list, name='message_list'),
    path('messages/<str:message_id>/', views.message_detail, name='message_detail'),
]
