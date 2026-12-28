from django.db import models
from Authentication.models import CustomUser
from Provider.models import ProviderProfile,ProviderAvailability
# Create your models here.
class PatientProfile(models.Model):
    GENDER_CHOICES=[
        ('Male','Male'),
        ('Female','Female'),
        ('other','other')
    ]
    BLOOD_GROUP_CHOICES = [
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
    ]
    user=models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='patient_profile'
    )
    date_of_birth=models.DateField()
    gender=models.CharField(max_length=10,choices=GENDER_CHOICES)
    address=models.TextField()
    blood_group=models.CharField(
        max_length=3,
        choices=BLOOD_GROUP_CHOICES
    )

    def __str__(self):
        return self.user.email
