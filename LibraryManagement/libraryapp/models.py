from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=120)
    isbn = models.CharField(max_length=30)
    category = models.CharField(max_length=80)
    quantity = models.PositiveIntegerField()

    class Meta:
        db_table = 'library_book_3'

    def __str__(self):
        return str(self.title)
