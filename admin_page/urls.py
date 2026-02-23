from django.urls import path
from .decorators import admin_required
from .views import (
    ListCarsView,
    AddCarView,
    UpdateCarView,
    DetailCarView,
    DeleteCarView,

    CarTypeView,
    LocationView,
    InsuranceView,
    MaintenanceView,
    BookingsView,
    PaymentsView,
    UserView,
)

urlpatterns = [

    # ======================================================
    # CAR CRUD
    # ======================================================

    path('cars/', admin_required(ListCarsView.as_view()), name='list-cars'),

    path('cars/add/', admin_required(AddCarView.as_view()), name='add-car'),

    path('cars/<int:pk>/detail/', admin_required(DetailCarView.as_view()), name='detail-car'),

    path('cars/<int:pk>/edit/', admin_required(UpdateCarView.as_view()), name='update-car'),
    path('cars/<int:pk>/delete/', admin_required(DeleteCarView.as_view()), name='delete-car'),


    # ======================================================
    # ADMIN PAGES (LIST + ADD SAME PAGE)
    # ======================================================

    path('car-types/', admin_required(CarTypeView.as_view()), name='admin_car_type'),

    path('locations/', admin_required(LocationView.as_view()), name='admin_location'),

    path('insurances/', admin_required(InsuranceView.as_view()), name='admin_insurance'),

    path('maintainances/', admin_required(MaintenanceView.as_view()), name='admin_maintenance'),

    path("bookings/", admin_required(BookingsView.as_view()), name="admin_bookings"),
    path("payments/", admin_required(PaymentsView.as_view()), name="admin_payments"),
    path("users/", admin_required(UserView.as_view()), name="admin_users"),

]
