from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    stock = models.PositiveIntegerField()
    description = models.TextField(blank=True)

    class Meta:
        db_table = 'shopping_product_5'

    def __str__(self):
        return str(self.name)
