from django.db import models

class Course(models.Model):
    course_name = models.CharField(max_length=150)
    course_code = models.CharField(max_length=30)
    duration = models.CharField(max_length=50)
    fees = models.DecimalField(max_digits=12, decimal_places=2)
    department = models.CharField(max_length=100)

    class Meta:
        db_table = 'college_course_7'

    def __str__(self):
        return str(self.course_name)
