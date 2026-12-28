from django.db import models
from Authentication.models import CustomUser
# Create your models here.
class ProviderProfile(models.Model):
    user=models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='provider_profile'
    )
    specialization=models.CharField(max_length=20)
    qualification=models.CharField(max_length=50)
    experience=models.PositiveIntegerField()
    clinic_address=models.TextField()

    def __str__(self):
        return self.user.email

class ProviderAvailability(models.Model):

    provider = models.ForeignKey(
        ProviderProfile,
        on_delete=models.CASCADE,
        related_name='availabilities'
    )

    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    slot_duration = models.PositiveIntegerField(default=30)

    def clean(self):
        from django.core.exceptions import ValidationError

        if self.end_time <= self.start_time:
            raise ValidationError(
            "End time must be greater than start time."
        )

        if self.slot_duration <= 0:
            raise ValidationError(
            "Slot duration must be greater than zero."
        )

    def __str__(self):
        return f"{self.provider.user.email} - {self.start_time}"