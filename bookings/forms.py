from django import forms
from datetime import datetime
from django.utils import timezone
from cars.models import Car, Location

class BookingForm(forms.Form):
    start_date = forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local", "class": "form-control"}
        )
    )
    end_date = forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local", "class": "form-control"}
        )
    )
    pickup_location = forms.ModelChoiceField(
        queryset=Location.objects.all(),
        label="Pickup location",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    dropoff_location = forms.ModelChoiceField(
        queryset=Location.objects.all(),
        label="Drop-off location",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    def __init__(self, *args, **kwargs):
        car = kwargs.pop("car", None)
        super().__init__(*args, **kwargs)

        if car:
            # if your Car model has current_location FK
            if hasattr(car, "current_location") and car.current_location:
                self.fields["pickup_location"].queryset = Location.objects.filter(
                    id=car.current_location.id
                )
            else:
                # fallback: show all locations
                self.fields["pickup_location"].queryset = Location.objects.all()

    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get("start_date")
        end = cleaned_data.get("end_date")

        if not start or not end:
            return cleaned_data

        if start < timezone.now():
            raise forms.ValidationError("Start date must be in the future.")

        if end <= start:
            raise forms.ValidationError("End date must be after start date.")

        return cleaned_data
    
