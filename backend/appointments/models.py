from django.db import models
from doctors.models import Doctor

class Appointment(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('Admitted', 'Admitted'),
        ('Discharged', 'Discharged'),
        ('Observation', 'Observation'),
        ('Critical', 'Critical'),
    ]

    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateField()
    time = models.TimeField()
    patient_name = models.CharField(max_length=255)
    patient_age = models.IntegerField()
    patient_gender = models.CharField(max_length=20, choices=GENDER_CHOICES)
    disease = models.CharField(max_length=255, default='General Consultation')
    admission_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Admitted')

    def __str__(self):
        return f"{self.patient_name} - {self.doctor.name}"
