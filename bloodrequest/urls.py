from django.urls import path
from . import views

app_name = 'bloodrequest'

urlpatterns = [
    path('', views.blood_request_list, name='request_list'),
    path('new/', views.blood_request_form, name='request_form'),
    path('request/<int:request_id>/', views.donor_recommendations, name='donor_recommendations'),
    path('request/<int:request_id>/status/', views.request_status, name='request_status'),
    path('request/<int:request_id>/contact/<int:donor_id>/', views.send_donor_request, name='send_donor_request'),
]
