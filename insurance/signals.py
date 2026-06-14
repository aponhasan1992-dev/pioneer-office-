from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

from insurance.models import FireRiskItem


@receiver([post_save, post_delete], sender=FireRiskItem)
def update_firepolicy(sender, instance, **kwargs):
    policy = instance.policy
    policy.calculate_totals()
    policy.save()