from django.contrib import admin
from .models import ( CarType, Location, Car, Insurance,maintainance,CarImage)

@admin.register(CarType)
class CarTypeAdmin(admin.ModelAdmin):
    list_display = ('type_name', 'base_price_per_day', 'created_at')

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'state', 'country', 'pincode')

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('brand','model','registration_number','car_type','location','fuel_type','is_available')

@admin.register(Insurance)
class InsuranceAdmin(admin.ModelAdmin):
    list_display = ('car', 'provider', 'policy_number', 'start_date', 'end_date')

@admin.register(maintainance)
class maintainanceAdmin(admin.ModelAdmin):
    list_display = ('car', 'maintainance_type', 'start_date', 'end_date', 'cost')

@admin.register(CarImage)
class CarImageAdmin(admin.ModelAdmin):
    list_display = ('car', 'image' ,'uploaded_at')