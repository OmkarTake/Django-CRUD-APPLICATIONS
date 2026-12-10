from django.db import models

class ServiceRecord(models.Model):
    customer_name = models.CharField(max_length=120)
    vehicle_number = models.CharField(max_length=30)
    vehicle_model = models.CharField(max_length=100)
    service_type = models.CharField(max_length=100)
    service_date = models.DateField()

    class Meta:
        db_table = 'vehicle_service_9'

    def __str__(self):
        return str(self.customer_name)
