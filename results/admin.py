from django.contrib import admin
from .models import TestResult

@admin.register(TestResult)
class TestResultAdmin(admin.ModelAdmin):
    list_display = ("user", "test", "score", "taken_at")
    list_filter = ("test", "score", "taken_at")
    search_fields = ("user__username", "test__title")
