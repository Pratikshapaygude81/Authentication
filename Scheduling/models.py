from django.db import models
from Patient.models import PatientProfile
from Provider.models import ProviderProfile, ProviderAvailability
from django.core.exceptions import ValidationError
class RecurringAppointment(models.Model):
    FREQUENCY_CHOICES=[
        ('Daily','Daily'),
        ('Weekly','Weekly'),
        ('Monthly','Monthly')
    ]
    patient=models.ForeignKey(PatientProfile,on_delete=models.CASCADE,related_name='recurring_appointments')
    provider=models.ForeignKey(ProviderProfile,on_delete=models.CASCADE,related_name="recurring_appointments")

    frequency=models.CharField(max_length=10,choices=FREQUENCY_CHOICES)
    start_datetime=models.DateTimeField()
    occurrence_count=models.PositiveIntegerField(null=True,blank=True)
    end_date=models.DateField(null=True,blank=True)
    reason=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    def clean(self):
        if self.occurrence_count is not None and self.end_date is not None:
            raise ValidationError(
            "Provide either occurrence count or end date, not both."
        )

        if self.occurrence_count is None and self.end_date is None:
            raise ValidationError(
            "Either occurrence count or end date is required."
        )

        if self.occurrence_count is not None and self.occurrence_count <= 0:
            raise ValidationError(
            "Occurrence count must be greater than zero."
        )

        if self.end_date and self.start_datetime.date() > self.end_date:
            raise ValidationError(
            "End date must be on or after the start date."
        )
    def __str__(self):
        return f"{self.patient}-{self.frequency}"

    class Meta:
        constraints = [
        models.CheckConstraint(
            condition=(
                models.Q(
                    occurrence_count__gt=0,
                    end_date__isnull=True
                ) |
                models.Q(
                    occurrence_count__isnull=True,
                    end_date__isnull=False
                )
            ),
            name='recurring_duration_exactly_one'
        )
    ]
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
    recurring_appointment = models.ForeignKey(
    RecurringAppointment,
    on_delete=models.PROTECT,
    null=True,
    blank=True,
    related_name='appointments'
)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient} - {self.provider} - {self.appointment_datetime}"