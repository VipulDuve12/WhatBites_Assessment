from django.db import models
from django.contrib.auth import get_member_model

Member = get_member_model()

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    created_by = models.ForeignKey(Member, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
