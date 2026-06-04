from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=255)
    specialty = models.CharField(max_length=255)
    experience = models.CharField(max_length=100)
    fee = models.CharField(max_length=100)
    desc = models.TextField()
    img = models.URLField(max_length=500)

    def __str__(self):
        return self.name
