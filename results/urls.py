from django.urls import path
from .views import TestResultListCreateView

urlpatterns = [
    path('', TestResultListCreateView.as_view(), name='test-results'),
]
