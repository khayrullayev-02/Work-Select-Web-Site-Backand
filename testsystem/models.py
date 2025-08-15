from django.db import models
from django.conf import settings
from careers.models import CareerProfile

class Test(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Question(models.Model):
    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField()

    def __str__(self):
        return f"{self.test.name}: {self.text[:40]}"

class AnswerOption(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    text = models.CharField(max_length=255)
    score = models.IntegerField(default=0)
    career = models.ForeignKey(CareerProfile, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.text} ({self.score})"

class UserTestResult(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='test_results'
    )
    test = models.ForeignKey(
        Test,
        on_delete=models.CASCADE,
        related_name='user_test_results'  # <-- oldingi 'results' o‘rniga
    )
    total_score = models.IntegerField(default=0)
    suggested_career = models.ForeignKey(
        CareerProfile,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    taken_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.test.name} ({self.total_score})"