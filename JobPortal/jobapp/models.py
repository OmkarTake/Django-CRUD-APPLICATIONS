from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=150)
    company = models.CharField(max_length=120)
    location = models.CharField(max_length=120)
    job_type = models.CharField(max_length=50)
    salary = models.CharField(max_length=80)

    class Meta:
        db_table = 'job_posting_6'

    def __str__(self):
        return str(self.title)
