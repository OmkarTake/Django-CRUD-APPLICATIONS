from django.db import models

class Patient(models.Model):
    full_name = models.CharField(max_length=120)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=20)
    phone = models.CharField(max_length=15)
    diagnosis = models.CharField(max_length=200)

    class Meta:
        db_table = 'hospital_patient_4'

    def __str__(self):
        return str(self.full_name)
