
from django.shortcuts import get_object_or_404

from rest_framework import generics

from .models import Appointment

from .serializers import (
    AppointmentSerializer,
    AppointmentStatusSerializer,
    RecurringAppointmentSerializer,
    RescheduleAppointmentSerializer
)

from Patient.models import PatientProfile
from Patient.permissions import IsPatient
from Provider.permissions import IsProvider


# Patient books a one-time appointment
class AppointmentBookingView(generics.CreateAPIView):

    serializer_class = AppointmentSerializer
    permission_classes = [IsPatient]

    def perform_create(self, serializer):

        patient = get_object_or_404(
            PatientProfile,
            user=self.request.user
        )

        serializer.save(patient=patient)


# Patient creates a recurring appointment series
class RecurringAppointmentBookingView(generics.CreateAPIView):

    serializer_class = RecurringAppointmentSerializer
    permission_classes = [IsPatient]

    def perform_create(self, serializer):

        patient = get_object_or_404(
            PatientProfile,
            user=self.request.user
        )

        serializer.save(patient=patient)


# Patient views own appointments
class PatientAppointmentListView(generics.ListAPIView):

    serializer_class = AppointmentSerializer
    permission_classes = [IsPatient]

    def get_queryset(self):

        return Appointment.objects.filter(
            patient__user=self.request.user
        ).select_related(
            'patient',
            'provider',
            'availability',
            'recurring_appointment'
        )


# Patient cancels own appointment
class AppointmentCancelView(generics.UpdateAPIView):

    serializer_class = AppointmentSerializer
    permission_classes = [IsPatient]
    http_method_names = ['patch']

    def get_queryset(self):

        return Appointment.objects.filter(
            patient__user=self.request.user,
            status__in=['Pending', 'Confirmed']
        )

    def perform_update(self, serializer):

        serializer.save(status='Canceled')


# Patient reschedules one individual appointment
class AppointmentRescheduleView(generics.UpdateAPIView):

    serializer_class = RescheduleAppointmentSerializer
    permission_classes = [IsPatient]
    http_method_names = ['patch']

    def get_queryset(self):

        return Appointment.objects.filter(
            patient__user=self.request.user,
            status__in=['Pending', 'Confirmed']
        )


# Provider views own appointments
class ProviderAppointmentListView(generics.ListAPIView):

    serializer_class = AppointmentSerializer
    permission_classes = [IsProvider]

    def get_queryset(self):

        return Appointment.objects.filter(
            provider__user=self.request.user
        ).select_related(
            'patient',
            'provider',
            'availability',
            'recurring_appointment'
        )


# Provider updates appointment status
class AppointmentStatusUpdateView(generics.UpdateAPIView):

    serializer_class = AppointmentStatusSerializer
    permission_classes = [IsProvider]
    http_method_names = ['patch']

    def get_queryset(self):

        return Appointment.objects.filter(
            provider__user=self.request.user,
            status__in=['Pending', 'Confirmed']
        )
