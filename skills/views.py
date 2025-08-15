from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Skill, UserSkill
from .serializers import SkillSerializer, UserSkillSerializer, UserSkillCreateSerializer

class SkillListView(generics.ListAPIView):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    permission_classes = [IsAuthenticated]

class UserSkillListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserSkill.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method == "POST":
            return UserSkillCreateSerializer
        return UserSkillSerializer

    def create(self, request, *args, **kwargs):
        serializer = UserSkillCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        skill = serializer.validated_data['skill']
        level = serializer.validated_data['level']
        user = request.user

        if UserSkill.objects.filter(user=user, skill=skill).exists():
            return Response({"detail": "Skill already exists."}, status=status.HTTP_400_BAD_REQUEST)

        UserSkill.objects.create(user=user, skill=skill, level=level)
        return Response({"detail": "Skill added successfully."}, status=status.HTTP_201_CREATED)
