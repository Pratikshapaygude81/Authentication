from django.urls import path

from .views import (
    AppointmentBookingView,
    PatientAppointmentListView,
    AppointmentCancelView,
    ProviderAppointmentListView,
    AppointmentStatusUpdateView
)

urlpatterns = [
    path(
        'appointments/book/',
        AppointmentBookingView.as_view(),
        name='appointment-booking'
    ),

    path(
        'appointments/',
        PatientAppointmentListView.as_view(),
        name='patient-appointments'
    ),

    path(
        'appointments/<int:pk>/cancel/',
        AppointmentCancelView.as_view(),
        name='appointment-cancel'
    ),

    path(
        'provider/appointments/',
        ProviderAppointmentListView.as_view(),
        name='provider-appointments'
    ),

    path(
        'provider/appointments/<int:pk>/status/',
        AppointmentStatusUpdateView.as_view(),
        name='appointment-status-update'
    ),
]