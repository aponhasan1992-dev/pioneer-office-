from django.db import models

class Department(models.Model):
    code = models.CharField(max_length=20, unique=True)  # ADD THIS
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


