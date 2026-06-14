from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Product(models.Model):

    STATUS_CHOICES = (
        ('DRAFT', 'Draft'),
        ('QUOTATION', 'Quotation'),
        ('POLICY', 'Policy'),
    )

    # ===============================
    # Core Fields
    # ===============================
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100)
    sum_insured = models.DecimalField(max_digits=12, decimal_places=2)
    rate = models.DecimalField(max_digits=5, decimal_places=2)
    premium = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)

    # ===============================
    # Policy Fields
    # ===============================
    policy_number = models.CharField(max_length=50, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='DRAFT')
    issue_date = models.DateTimeField(default=timezone.now)

    # ===============================
    # Audit Fields
    # ===============================
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # ===============================
    # Save Method
    # ===============================
    def save(self, *args, **kwargs):

        # Premium calculate
        self.premium = (self.sum_insured * self.rate) / 100

        # Save first to get ID
        super().save(*args, **kwargs)

        # Policy number generate if status = POLICY
        if self.status == "POLICY" and not self.policy_number:
            self.policy_number = f"POL-{timezone.now().year}-{self.id:05d}"
            super().save(update_fields=['policy_number'])

    # ===============================
    # String Representation
    # ===============================
    def __str__(self):
        return f"{self.status} - {self.policy_number or 'Quotation-' + str(self.id)}"