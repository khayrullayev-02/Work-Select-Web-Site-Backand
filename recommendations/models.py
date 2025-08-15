from django.db import models
from django.conf import settings
from careers.models import CareerProfile
from courses.models import Course

class Recommendation(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="recommendations")
    career = models.ForeignKey(CareerProfile, on_delete=models.CASCADE, related_name="recommendations")
    courses = models.ManyToManyField(Course, related_name="recommendations", blank=True)
    score = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} → {self.career.title} ({self.score:.0f})"
