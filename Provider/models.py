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
