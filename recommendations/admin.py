from django.contrib import admin
from .models import Recommendation

@admin.register(Recommendation)
class RecommendationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'career', 'score', 'created_at')
    list_filter = ('career',)
    search_fields = ('user__username', 'career__title')
