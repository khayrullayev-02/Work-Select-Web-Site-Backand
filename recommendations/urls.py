from django.urls import path
from .views import RecommendationListView, GenerateRecommendationView

urlpatterns = [
    path('', RecommendationListView.as_view(), name='recommendation-list'),
    path('generate/', GenerateRecommendationView.as_view(), name='recommendation-generate'),
]
