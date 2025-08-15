from rest_framework import generics, permissions
from .models import CareerProfile
from .serializers import CareerProfileSerializer

class CareerListView(generics.ListCreateAPIView):
    queryset = CareerProfile.objects.all()
    serializer_class = CareerProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class CareerDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = CareerProfile.objects.all()
    serializer_class = CareerProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
