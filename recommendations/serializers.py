from rest_framework import serializers
from .models import Recommendation
from careers.serializers import CareerProfileSerializer
from courses.serializers import CourseSerializer

class RecommendationSerializer(serializers.ModelSerializer):
    career = CareerProfileSerializer(read_only=True)
    courses = CourseSerializer(many=True, read_only=True)

    class Meta:
        model = Recommendation
        fields = ['id', 'career', 'courses', 'score', 'created_at']
