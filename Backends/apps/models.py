from django.db import models

# Create your models here.
class Apps(models.Model):
    name = models.CharField(max_length=255)
    email = models.CharField(max_length=150)
    date_of_birth = models.DateField()
    class_name = models.CharField(max_length=255)
    SECTIONS_CHOICES= (
        ('A', 'Section A'),
        ('B', 'Section B'),
        ('C', 'Section C'),
    )
    section = models.CharField(max_length=1, choices=SECTIONS_CHOICES)
    address = models.TextField()
    admition_date = models.DateField()
     

    def __str__(self):
        return self.name