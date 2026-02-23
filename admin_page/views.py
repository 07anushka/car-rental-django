from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.views import View
from django.shortcuts import redirect
from django.contrib import messages
from django.utils.decorators import method_decorator
from payments.models import Payment
from accounts.models import User
from cars.models import Car, CarType, Location, Insurance, maintainance
from bookings.models import Booking
from .forms import CarForm
from .decorators import admin_required


# ======================================================
# STAFF PROTECTED BASE VIEW
# ======================================================

@method_decorator(admin_required, name='dispatch')
class StaffProtectedView(View):
    pass


# ======================================================
# CAR TYPE (LIST + ADD)
# ======================================================

class CarTypeView(StaffProtectedView, ListView):
    model = CarType
    template_name = "admin_page/car_type.html"
    context_object_name = "objects"

    def post(self, request, *args, **kwargs):
        CarType.objects.create(
            type_name=request.POST.get("type_name"),
            description=request.POST.get("description"),
            base_price_per_day=request.POST.get("base_price_per_day")
        )

        messages.success(request, "Car Type added successfully.")
        return redirect("admin_car_type")


# ======================================================
# LOCATION (LIST + ADD)
# ======================================================

class LocationView(StaffProtectedView, ListView):
    model = Location
    template_name = "admin_page/location.html"
    context_object_name = "objects"

    def post(self, request, *args, **kwargs):
        Location.objects.create(
            name=request.POST.get("name"),
            address=request.POST.get("address"),
            city=request.POST.get("city"),
            state=request.POST.get("state"),
            country=request.POST.get("country"),
            pincode=request.POST.get("pincode"),
        )

        messages.success(request, "Location added successfully.")
        return redirect("admin_location")


# ======================================================
# INSURANCE (LIST + ADD)
# ======================================================

class InsuranceView(StaffProtectedView, ListView):
    model = Insurance
    template_name = "admin_page/insurance.html"
    context_object_name = "objects"

    def post(self, request, *args, **kwargs):
        Insurance.objects.create(
            car_id=request.POST.get("car"),
            provider=request.POST.get("provider"),
            policy_number=request.POST.get("policy_number"),
            coverage_details=request.POST.get("coverage_details"),
            start_date=request.POST.get("start_date"),
            end_date=request.POST.get("end_date"),
        )

        messages.success(request, "Insurance added successfully.")
        return redirect("admin_insurance")


# ======================================================
# MAINTAINANCE (LIST + ADD)
# ======================================================

class MaintenanceView(StaffProtectedView, ListView):
    model = maintainance
    template_name = "admin_page/maintenance.html"
    context_object_name = "objects"

    def post(self, request, *args, **kwargs):
        maintainance.objects.create(
            car_id=request.POST.get("car"),
            maintainance_type=request.POST.get("maintainance_type"),
            service_repair=request.POST.get("service_repair"),
            start_date=request.POST.get("start_date"),
            end_date=request.POST.get("end_date"),
            description=request.POST.get("description"),
            cost=request.POST.get("cost"),
        )

        messages.success(request, "Maintenance added successfully.")
        return redirect("admin_maintenance")





class BookingsView(StaffProtectedView, ListView):
    model = Booking
    template_name = "admin_page/bookings.html"
    context_object_name = "objects"
    ordering = ['-created_at']

    def get_queryset(self):
        return Booking.objects.select_related(
            "user",
            "car",
            "pickup_location",
            "dropoff_location"
        )



class PaymentsView(StaffProtectedView, ListView):
    model = Payment
    template_name = "admin_page/payments.html"
    context_object_name = "objects"
    ordering = ['-paid_at']

    def get_queryset(self):
        return Payment.objects.select_related(
            "booking",
            "booking__user"
        )


class UserView(StaffProtectedView, ListView):
    model = User
    template_name = "admin_page/users.html"
    context_object_name = "objects"
    ordering = ['-id']



class ListCarsView(ListView):
    model = Car
    template_name = "admin_page/list_car.html"
    context_object_name = "cars"


class AddCarView(CreateView):
    model = Car
    form_class = CarForm
    template_name = "admin_page/add_car.html"

    def get_success_url(self):
        return "/admin_page/cars/"


class UpdateCarView(UpdateView):
    model = Car
    form_class = CarForm
    template_name = "admin_page/update_car.html"

    def get_success_url(self):
        return "/admin_page/cars/"


class DetailCarView(DetailView):
    model = Car
    template_name = "admin_page/detail_car.html"
    context_object_name = "car"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["bookings"] = Booking.objects.filter(
            car=self.object
        ).order_by("-created_at")
        return context


class DeleteCarView(DeleteView):
    model = Car
    template_name = "admin_page/delete_car.html"

    def get_success_url(self):
        return "/admin_page/cars/"
