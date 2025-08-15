from rest_framework import serializers
from .models import Skill, UserSkill

class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ['id', 'name', 'description']


class UserSkillSerializer(serializers.ModelSerializer):
    skill = SkillSerializer(read_only=True)
    skill_id = serializers.PrimaryKeyRelatedField(
        queryset=Skill.objects.all(),
        source='skill',
        write_only=True
    )

    class Meta:
        model = UserSkill
        fields = ['id', 'user', 'skill', 'skill_id', 'level', 'years_of_experience']
        read_only_fields = ['user']


class UserSkillCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserSkill
        fields = ['skill', 'level', 'years_of_experience']
