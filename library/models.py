from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=120)
    year = models.IntegerField()
    genre = models.CharField(max_length=80, blank=True, default="")
    pages = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.title} ({self.year})"