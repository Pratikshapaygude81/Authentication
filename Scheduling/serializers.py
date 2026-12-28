from datetime import timedelta

from rest_framework import serializers

from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Appointment
        fields = [
            'id',
            'patient',
            'provider',
            'availability',
            'appointment_datetime',
            'reason',
            'status',
            'created_at'
        ]
        read_only_fields = [
            'id',
            'patient',
            'status',
            'created_at'
        ]

    def validate(self, attrs):
        availability = attrs.get(
            'availability',
            getattr(self.instance, 'availability', None)
        )
        provider = attrs.get(
            'provider',
            getattr(self.instance, 'provider', None)
        )
        appointment_datetime = attrs.get(
            'appointment_datetime',
            getattr(self.instance, 'appointment_datetime', None)
        )

        if not availability or not provider or not appointment_datetime:
            return attrs

        if availability.provider != provider:
            raise serializers.ValidationError(
                "This availability does not belong to the selected provider."
            )

        if appointment_datetime < availability.start_time:
            raise serializers.ValidationError(
                "Appointment is before the available time."
            )

        appointment_end = appointment_datetime + timedelta(
            minutes=availability.slot_duration
        )

        if appointment_end > availability.end_time:
            raise serializers.ValidationError(
                "Appointment exceeds the available time."
            )

        elapsed = (
            appointment_datetime - availability.start_time
        ).total_seconds()

        if elapsed % (availability.slot_duration * 60) != 0:
            raise serializers.ValidationError(
                "Please select a valid appointment slot."
            )

        existing_appointments = Appointment.objects.filter(
            availability=availability,
            appointment_datetime=appointment_datetime
        ).exclude(status='Canceled')

        if self.instance:
            existing_appointments = existing_appointments.exclude(
                pk=self.instance.pk
            )

        if existing_appointments.exists():
            raise serializers.ValidationError(
                "This appointment slot is already booked."
            )

        return attrs


class AppointmentStatusSerializer(serializers.ModelSerializer):

    class Meta:
        model = Appointment
        fields = ['status']

    def validate_status(self, value):
        current_status = self.instance.status

        allowed_transitions = {
            'Pending': ['Confirmed', 'Canceled'],
            'Confirmed': ['Completed', 'Canceled'],
        }

        if value not in allowed_transitions.get(current_status, []):
            raise serializers.ValidationError(
                "This status change is not allowed."
            )

        return value