from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import PatientProfile
from .serializers import PatientRegistrationSerializer


class PatientViewSet(ModelViewSet):
    serializer_class = PatientRegistrationSerializer
    permission_class=['AllowAny']
    def get_queryset(self):
        user = self.request.user

        if not user.is_authenticated:
            return PatientProfile.objects.none()

        return PatientProfile.objects.filter(user=user)

    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]

        return [IsAuthenticated()]
    def perform_destroy(self, instance):
        instance.user.delete()


