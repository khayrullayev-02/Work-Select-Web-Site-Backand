from rest_framework import serializers
from .models import CareerProfile
from skills.serializers import SkillSerializer

class CareerProfileSerializer(serializers.ModelSerializer):
    skills_required = SkillSerializer(many=True, read_only=True)
    skill_ids = serializers.PrimaryKeyRelatedField(
        many=True, queryset=__import__('skills').models.Skill.objects.all(),
        write_only=True, source='skills_required'
    )

    class Meta:
        model = CareerProfile
        fields = ['id', 'title', 'description', 'skills_required', 'skill_ids',
                  'salary_min', 'salary_max', 'demand_level']
