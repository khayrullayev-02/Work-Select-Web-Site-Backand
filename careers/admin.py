from django.contrib import admin
from .models import CareerProfile

@admin.register(CareerProfile)
class CareerProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'salary_min', 'salary_max', 'demand_level')
    search_fields = ('title', 'description')
    filter_horizontal = ('skills_required',)
    list_filter = ('demand_level',)
