from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import ProviderProfile
from .serializers import ProviderRegistrationSerializer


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
