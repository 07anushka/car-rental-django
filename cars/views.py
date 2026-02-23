from django.views.generic import ListView, DetailView
from .models import Car
from bookings.forms import BookingForm
from bookings.models import Booking
from django.shortcuts import redirect



class CarListView(ListView):
    model = Car
    template_name = "cars/car_list.html"
    context_object_name = "cars"


class CarDetailView(DetailView):
    model = Car
    template_name = "cars/car_details.html"
    context_object_name = "car"
    slug_field = "slug"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['booking_form'] = BookingForm(car=self.object.model)
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        context = self.get_context_data(object=self.object)
        print(request.POST,"post data in car detail view")
        booking_form = BookingForm(request.POST,car=self.object.model)

        if booking_form.is_valid():
            start_date = booking_form.cleaned_data["start_date"]
            end_date = booking_form.cleaned_data["end_date"]
            pickup_location = booking_form.cleaned_data["pickup_location"]
            dropoff_location = booking_form.cleaned_data["dropoff_location"]
            booking = Booking.objects.create(
                car = self.object,
                user = request.user,
                start_date = start_date,
                end_date = end_date,
                status = 'pending',
                base_price_per_day = self.object.base_price_per_day,
                total_days = (end_date - start_date).days,
                total_amount = self.object.base_price_per_day * (end_date - start_date).days,
                pickup_location = pickup_location,
                dropoff_location = dropoff_location
            )
            return redirect(f'/bookings/booking-summary/{booking.slug}/')
        
        else:
            context["booking_form"] = booking_form
        return self.render_to_response(context)