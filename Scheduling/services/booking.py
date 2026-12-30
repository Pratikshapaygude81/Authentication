
from django.core.exceptions import ValidationError
from django.db import transaction

from Scheduling.models import RecurringAppointment, Appointment

from Scheduling.services.recurrence import generate_recurrence_dates
from Scheduling.services.availability import validate_recurrence_availability


@transaction.atomic
def create_recurring_appointments(
    patient,
    provider,
    frequency,
    start_datetime,
    reason,
    occurrence_count=None,
    end_date=None
):
    # Find provider availability for the first appointment.
    candidate_availability = provider.availabilities.filter(
        start_time__lte=start_datetime,
        end_time__gt=start_datetime
    ).order_by('start_time').first()

    if candidate_availability is None:
        raise ValidationError(
            "Provider is not available at the selected start time."
        )

    # Use the first availability's slot duration to generate the recurrence.
    appointment_dates = generate_recurrence_dates(
        start_datetime=start_datetime,
        frequency=frequency,
        slot_duration=candidate_availability.slot_duration,
        occurrence_count=occurrence_count,
        end_date=end_date
    )

    if not appointment_dates:
        raise ValidationError(
            "No appointment dates were generated."
        )

    # Validate every occurrence before saving anything.
    validated_appointments = validate_recurrence_availability(
        provider=provider,
        appointment_dates=appointment_dates
    )

    # Create the recurring appointment parent.
    recurring_appointment = RecurringAppointment.objects.create(
        patient=patient,
        provider=provider,
        frequency=frequency,
        start_datetime=start_datetime,
        occurrence_count=occurrence_count,
        end_date=end_date,
        reason=reason
    )

    # Create individual appointment records.
    appointments = [
        Appointment(
            patient=patient,
            provider=provider,
            availability=item["availability"],
            appointment_datetime=item["appointment_datetime"],
            reason=reason,
            recurring_appointment=recurring_appointment
        )
        for item in validated_appointments
    ]

    Appointment.objects.bulk_create(appointments)

    return recurring_appointment
