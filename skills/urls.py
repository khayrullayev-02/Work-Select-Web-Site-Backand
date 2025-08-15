from django.urls import path
from .views import SkillListView, UserSkillListCreateView

urlpatterns = [
    path('', SkillListView.as_view(), name='skill-list'),
    path('my/', UserSkillListCreateView.as_view(), name='user-skill-list-create'),
]
