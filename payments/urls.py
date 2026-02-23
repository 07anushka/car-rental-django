from django.urls import path
from . import views

urlpatterns = [
    path('create-order/<int:booking_id>/', views.create_order, name='create_order'),
    path('verify-payment/<int:booking_id>/', views.verify_payment, name='verify-payment'),
    path('payment-success/<int:booking_id>/', views.payment_success, name='payment-success'),
    path('payment-failure/', views.payment_failure, name='payment-failure'),
]