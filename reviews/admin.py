from django.contrib import admin
from .models import Review
# Register your models here.
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'car', 'rating', 'created_at', 'updated_at')