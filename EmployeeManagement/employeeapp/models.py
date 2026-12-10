from django.db import models

class Employee(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField(max_length=None)
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        db_table = 'employee_info_2'

    def __str__(self):
        return str(self.full_name)
