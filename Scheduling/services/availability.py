
from datetime import timedelta

from django.core.exceptions import ValidationError

from Provider.models import ProviderAvailability
from Scheduling.models import Appointment


def validate_recurrence_availability(
    provider,
    appointment_dates,
    exclude_appointment_id=None
):
    validated_appointments = []
    proposed_appointments = []

    for appointment_datetime in appointment_dates:

        availability_records = ProviderAvailability.objects.filter(
            provider=provider,
            start_time__lte=appointment_datetime,
            end_time__gt=appointment_datetime
        ).order_by('start_time')

        matching_availability = None

        for availability in availability_records:

            if availability.slot_duration <= 0:
                continue

            appointment_end = appointment_datetime + timedelta(
                minutes=availability.slot_duration
            )

            if appointment_end > availability.end_time:
                continue

            elapsed_seconds = (
                appointment_datetime - availability.start_time
            ).total_seconds()

            slot_seconds = availability.slot_duration * 60

            if elapsed_seconds % slot_seconds != 0:
                continue

            matching_availability = availability
            break

        if matching_availability is None:
            raise ValidationError(
                f"No available slot at {appointment_datetime}."
            )

        appointment_end = appointment_datetime + timedelta(
            minutes=matching_availability.slot_duration
        )

        # Check existing database appointments.
        existing_appointments = Appointment.objects.filter(
            provider=provider
        ).exclude(
            status__in=["Canceled", "Completed"]
        ).select_related("availability")

        if exclude_appointment_id is not None:
            existing_appointments = existing_appointments.exclude(
                pk=exclude_appointment_id
            )

        for existing in existing_appointments:

            existing_end = existing.appointment_datetime + timedelta(
                minutes=existing.availability.slot_duration
            )

            if (
                existing.appointment_datetime < appointment_end
                and existing_end > appointment_datetime
            ):
                raise ValidationError(
                    f"Appointment conflict at {appointment_datetime}."
                )

        # Check conflicts with other occurrences in this same series.
        for proposed in proposed_appointments:

            proposed_end = proposed["appointment_datetime"] + timedelta(
                minutes=proposed["availability"].slot_duration
            )

            if (
                proposed["appointment_datetime"] < appointment_end
                and proposed_end > appointment_datetime
            ):
                raise ValidationError(
                    f"Recurring appointments overlap at {appointment_datetime}."
                )

        current_appointment = {
            "appointment_datetime": appointment_datetime,
            "availability": matching_availability
        }

        validated_appointments.append(current_appointment)
        proposed_appointments.append(current_appointment)

    return validated_appointments
