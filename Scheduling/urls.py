
from django.urls import path

from .views import (
    AppointmentBookingView,
    PatientAppointmentListView,
    AppointmentCancelView,
    ProviderAppointmentListView,
    AppointmentStatusUpdateView,
    RecurringAppointmentBookingView,
    AppointmentRescheduleView
)

urlpatterns = [

    # One-time appointment booking
    path(
        'appointments/book/',
        AppointmentBookingView.as_view(),
        name='appointment-booking'
    ),

    # Recurring appointment booking
    path(
        'appointments/recurring/book/',
        RecurringAppointmentBookingView.as_view(),
        name='recurring-appointment-booking'
    ),

    # Patient views appointments
    path(
        'appointments/',
        PatientAppointmentListView.as_view(),
        name='patient-appointments'
    ),

    # Patient cancels appointment
    path(
        'appointments/<int:pk>/cancel/',
        AppointmentCancelView.as_view(),
        name='appointment-cancel'
    ),

    # Patient reschedules an individual appointment
    path(
        'appointments/<int:pk>/reschedule/',
        AppointmentRescheduleView.as_view(),
        name='appointment-reschedule'
    ),

    # Provider views appointments
    path(
        'provider/appointments/',
        ProviderAppointmentListView.as_view(),
        name='provider-appointments'
    ),

    # Provider updates appointment status
    path(
        'provider/appointments/<int:pk>/status/',
        AppointmentStatusUpdateView.as_view(),
        name='appointment-status-update'
    ),
]
