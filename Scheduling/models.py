from django.db import models
from Patient.models import PatientProfile
from Provider.models import ProviderProfile, ProviderAvailability


class Appointment(models.Model):

    STATUS = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Canceled', 'Canceled'),
        ('Completed', 'Completed')
    ]

    patient = models.ForeignKey(
        PatientProfile,
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    provider = models.ForeignKey(
        ProviderProfile,
        on_delete=models.CASCADE,
        related_name='scheduled_appointments'
    )

    availability = models.ForeignKey(
        ProviderAvailability,
        on_delete=models.PROTECT,
        related_name='appointments'
    )

    appointment_datetime = models.DateTimeField()

    reason = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient} - {self.provider} - {self.appointment_datetime}"