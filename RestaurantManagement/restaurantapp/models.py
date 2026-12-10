from django.db import models

class MenuItem(models.Model):
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=80)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    availability = models.BooleanField(default=True)
    description = models.TextField(blank=True)

    class Meta:
        db_table = 'restaurant_menu_8'

    def __str__(self):
        return str(self.name)
