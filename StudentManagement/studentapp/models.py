from django.db import models

class Student(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField(max_length=None)
    course = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    phone = models.CharField(max_length=15)

    class Meta:
        db_table = 'student_info_1'

    def __str__(self):
        return str(self.full_name)
