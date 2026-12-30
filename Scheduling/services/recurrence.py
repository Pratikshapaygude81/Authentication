from datetime import datetime, time,timedelta
from icalendar import Calendar, Event
import recurring_ical_events


def generate_recurrence_dates(
    start_datetime,
    frequency,
    slot_duration,
    occurrence_count=None,
    end_date=None
):
    calendar = Calendar()

    event = Event()
    event.add("summary", "Doctor Appointment")
    event.add("dtstart", start_datetime)

    end_datetime = start_datetime + timedelta(minutes=slot_duration)
    event.add("dtend", end_datetime)
    frequency_map = {
        "Daily": "DAILY",
        "Weekly": "WEEKLY",
        "Monthly": "MONTHLY"
    }

    rule = {
        "freq": frequency_map[frequency]
    }

    if occurrence_count is not None:
        rule["count"] = occurrence_count

    elif end_date is not None:
        rule["until"] = datetime.combine(
            end_date,
            time.max,
            tzinfo=start_datetime.tzinfo
    )

    event.add("rrule", rule)
    calendar.add_component(event)
    occurrences = recurring_ical_events.of(calendar).all()

    appointment_dates = []

    for occurrence in occurrences:
        appointment_dates.append(
            occurrence["DTSTART"].dt
        )

    return appointment_dates


