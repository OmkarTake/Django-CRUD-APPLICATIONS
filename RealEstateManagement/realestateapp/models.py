from django.db import models

class Property(models.Model):
    title = models.CharField(max_length=150)
    property_type = models.CharField(max_length=80)
    location = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    area_sqft = models.PositiveIntegerField()

    class Meta:
        db_table = 'realestate_property_10'

    def __str__(self):
        return str(self.title)
