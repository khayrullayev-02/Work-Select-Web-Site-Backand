from django.db import models
from django.contrib.auth import get_user_model
from testsystem.models import Test

User = get_user_model()

class TestResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="results")
    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name="results")
    score = models.DecimalField(max_digits=5, decimal_places=2)
    taken_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.test.title} ({self.score})"
