from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Recommendation
from .serializers import RecommendationSerializer
from .utils import generate_for_user
from careers.models import CareerProfile

class RecommendationListView(generics.ListAPIView):
    serializer_class = RecommendationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Recommendation.objects.filter(user=self.request.user).order_by('-score', '-created_at')

class GenerateRecommendationView(generics.CreateAPIView):
    serializer_class = RecommendationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, *args, **kwargs):
        user = request.user
        combined, course_qs = generate_for_user(user)

        created = []
        for career_id, score in combined.items():
            career = CareerProfile.objects.get(id=career_id)
            rec = Recommendation.objects.create(user=user, career=career, score=round(score * 100, 2))
            rec.courses.set(course_qs)
            created.append(rec)

        return Response(RecommendationSerializer(created, many=True).data, status=status.HTTP_201_CREATED)
