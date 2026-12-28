
from datetime import timedelta

from rest_framework import serializers

from .models import Appointment, RecurringAppointment

from Scheduling.services.booking import create_recurring_appointments
from Scheduling.services.rescheduling import reschedule_appointment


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
            'recurring_appointment',
            'created_at'
        ]

        read_only_fields = [
            'id',
            'patient',
            'status',
            'recurring_appointment',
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

        if availability.slot_duration <= 0:
            raise serializers.ValidationError(
                "Provider slot duration must be greater than zero."
            )

        appointment_end = appointment_datetime + timedelta(
            minutes=availability.slot_duration
        )

        if (
            appointment_datetime < availability.start_time
            or appointment_end > availability.end_time
        ):
            raise serializers.ValidationError(
                "Appointment is outside provider availability."
            )

        elapsed = (
            appointment_datetime - availability.start_time
        ).total_seconds()

        if elapsed % (availability.slot_duration * 60) != 0:
            raise serializers.ValidationError(
                "Please select a valid appointment slot."
            )

        existing_appointments = Appointment.objects.filter(
            provider=provider
        ).exclude(
            status__in=['Canceled', 'Completed']
        ).select_related('availability')

        if self.instance:
            existing_appointments = existing_appointments.exclude(
                pk=self.instance.pk
            )

        for existing in existing_appointments:

            existing_end = existing.appointment_datetime + timedelta(
                minutes=existing.availability.slot_duration
            )

            if (
                existing.appointment_datetime < appointment_end
                and existing_end > appointment_datetime
            ):
                raise serializers.ValidationError(
                    "This appointment time conflicts with an existing appointment."
                )

        return attrs


class RecurringAppointmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = RecurringAppointment

        fields = [
            'id',
            'patient',
            'provider',
            'frequency',
            'start_datetime',
            'occurrence_count',
            'end_date',
            'reason',
            'created_at'
        ]

        read_only_fields = [
            'id',
            'patient',
            'created_at'
        ]

    def validate(self, attrs):

        occurrence_count = attrs.get('occurrence_count')
        end_date = attrs.get('end_date')
        start_datetime = attrs.get('start_datetime')
        frequency = attrs.get('frequency')

        if frequency not in dict(RecurringAppointment.FREQUENCY_CHOICES):
            raise serializers.ValidationError(
                "Invalid recurrence frequency."
            )

        if occurrence_count is not None and end_date is not None:
            raise serializers.ValidationError(
                "Provide either occurrence count or end date, not both."
            )

        if occurrence_count is None and end_date is None:
            raise serializers.ValidationError(
                "Either occurrence count or end date is required."
            )

        if occurrence_count is not None and occurrence_count <= 0:
            raise serializers.ValidationError(
                "Occurrence count must be greater than zero."
            )

        if end_date is not None and end_date < start_datetime.date():
            raise serializers.ValidationError(
                "End date must be on or after the start date."
            )

        return attrs

    def create(self, validated_data):

        return create_recurring_appointments(**validated_data)


class RescheduleAppointmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Appointment
        fields = ['appointment_datetime']

    def update(self, instance, validated_data):

        new_datetime = validated_data['appointment_datetime']

        return reschedule_appointment(
            appointment=instance,
            new_datetime=new_datetime
        )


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
