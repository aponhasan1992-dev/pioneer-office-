from django.db import models

class NumberSeries(models.Model):
    module = models.CharField(max_length=100)
    prefix = models.CharField(max_length=20)
    next_number = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.module