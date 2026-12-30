
from django.db import transaction

from Provider.models import ProviderAvailability
from Scheduling.services.availability import validate_recurrence_availability


@transaction.atomic
def reschedule_appointment(appointment, new_datetime):

    # Lock the provider's availability records during rescheduling.
    list(
        ProviderAvailability.objects.select_for_update().filter(
            provider=appointment.provider
        )
    )

    # Validate the new appointment time.
    validated = validate_recurrence_availability(
        provider=appointment.provider,
        appointment_dates=[new_datetime],
        exclude_appointment_id=appointment.id
    )

    # Update only this individual appointment.
    appointment.appointment_datetime = new_datetime
    appointment.availability = validated[0]["availability"]

    appointment.save(
        update_fields=["appointment_datetime", "availability"]
    )

    return appointment
