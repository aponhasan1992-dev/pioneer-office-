from django.db import models
from .company import Company
from .currency import Currency

class SystemSettings(models.Model):
    company = models.OneToOneField(
        Company,
        on_delete=models.CASCADE
    )

    currency = models.ForeignKey(
        Currency,
        on_delete=models.SET_NULL,
        null=True
    )

    fiscal_year_lock = models.BooleanField(default=False)

    def __str__(self):
        return "System Settings"