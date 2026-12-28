from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import generics
from .permissions import IsProvider
from .models import ProviderProfile,ProviderAvailability
from .serializers import ProviderRegistrationSerializer,ProviderAvailabilitySerializer


class ProviderViewSet(ModelViewSet):
    serializer_class = ProviderRegistrationSerializer

    def get_queryset(self):
        user = self.request.user

        if not user.is_authenticated:
            return ProviderProfile.objects.none()

        return ProviderProfile.objects.filter(user=user)

    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]

        return [IsAuthenticated()]
    def perform_destroy(self, instance):
            instance.user.delete()

class ProviderAvailabilityView(generics.ListCreateAPIView):
    serializer_class = ProviderAvailabilitySerializer
    permission_classes = [IsProvider]

    def get_queryset(self):
        return ProviderAvailability.objects.filter(
            provider__user=self.request.user
        )

    def perform_create(self, serializer):
        provider = self.request.user.provider_profile
        serializer.save(provider=provider)
     
     
