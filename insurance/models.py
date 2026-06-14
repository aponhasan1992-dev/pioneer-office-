from typing import Any
from django.db import models
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal, ROUND_HALF_UP
from django.core.exceptions import ValidationError
import pycountry


# =====================================================
# HELPERS
# =====================================================

def one_year_later():
    return timezone.now().date() + timedelta(days=365)


def round2(value):
    if value is None:
        return Decimal("0.00")
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def get_currency_choices():
    return sorted(
        [(c.alpha_3, f"{c.alpha_3} - {c.name}") for c in pycountry.currencies if hasattr(c, "alpha_3")]
    )


CURRENCY_CHOICES = get_currency_choices()

COUNTRY_CHOICES = sorted(
    [(c.alpha_2, c.name) for c in pycountry.countries],
    key=lambda x: x[1]
)


# =====================================================
# BASE POLICY
# =====================================================

class BasePolicy(models.Model):
    policy_no = models.CharField(max_length=50, unique=True)
    group_name = models.CharField(max_length=100,blank=True,null=True)
    insured_name = models.CharField(max_length=255)
    insured_address = models.TextField()

    issue_date = models.DateField(default=timezone.now)
    period_from = models.DateField(default=timezone.now)
    period_to = models.DateField(default=one_year_later)

    net_premium = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    stamp_duty = models.DecimalField(max_digits=18, decimal_places=2, default=0)

    vat_exempted = models.CharField(
        max_length=10,
        choices=[("YES", "Yes"), ("NO", "No")],
        default="NO"
    )

    vat_rate = models.DecimalField(max_digits=5, decimal_places=2, default=15)
    vat_amount = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    total_premium = models.DecimalField(max_digits=18, decimal_places=2, default=0)

    class Meta:
        abstract = True

    def calculate_vat(self):
        if self.vat_exempted == "YES":
            self.vat_amount = Decimal("0")
        else:
            self.vat_amount = round2(
                self.net_premium * self.vat_rate / Decimal("100")
            )

    def calculate_total(self):
        self.calculate_vat()
        self.total_premium = round2(
            self.net_premium + self.stamp_duty + self.vat_amount
        )


# =====================================================
# FIRE POLICY
# =====================================================

class FirePolicy(BasePolicy):
    total_sum_insured = models.DecimalField(
        max_digits=18,
        decimal_places=2,
        default=0
    )

    def clean(self):
        errors = {}

        if self.period_to <= self.period_from:
            errors["period_to"] = "Period To must be greater than Period From."

        if self.issue_date > self.period_from:
            errors["issue_date"] = (
                "Issue date cannot be later than policy start date."
            )

        if errors:
            raise ValidationError(errors)


# =====================================================
# FIRE ITEM
# =====================================================

class FireRiskItem(models.Model):
    policy = models.ForeignKey(
        FirePolicy,
        on_delete=models.CASCADE,
        related_name="items"
    )

    risk = models.CharField(max_length=100)
    sum_insured = models.DecimalField(max_digits=18, decimal_places=2)
    rate = models.DecimalField(max_digits=8, decimal_places=4)
    premium = models.DecimalField(max_digits=18, decimal_places=2, default=0)

    loading = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    fea = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    ve = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    discount = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    special_discount = models.DecimalField(max_digits=6, decimal_places=2, default=0)

    def clean(self):
        errors = {}

        if self.sum_insured is not None and self.sum_insured <= 0:
            errors["sum_insured"] = "Sum insured must be greater than zero."

        if self.rate is not None and self.rate <= 0:
            errors["rate"] = "Rate must be greater than zero."

        for field in [
            "loading",
            "fea",
            "ve",
            "discount",
            "special_discount",
        ]:
            value = getattr(self, field)

            if value is not None and value < 0:
                errors[field] = f"{field.replace('_', ' ').title()} cannot be negative."

        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        self.full_clean()  # clean() call হবে
        self.premium = round2(
            self.sum_insured * self.rate / Decimal("100")
        )
        super().save(*args, **kwargs)

# =====================================================
# FIRE ENDORSEMENT
# =====================================================

class FireEndorsement(models.Model):
    firepolicy = models.ForeignKey(FirePolicy, on_delete=models.CASCADE)
    endorsement_no = models.CharField(max_length=100, unique=True, blank=True)
    date = models.DateTimeField(default=timezone.now)
    endorsement_type = models.CharField(max_length=50,choices=[("CORRECTION", "Correction"), ("CANCELLATION", "Cancellation"), ("ADDITIONAL", "Additional")])
    narration = models.TextField()
    total_sum_insured = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    additional_premium = models.DecimalField(max_digits=18, decimal_places=2, default=0)


# =====================================================
# MARINE COVER NOTE
# =====================================================

class MarineCoverNote(BasePolicy):

    total_sum_insured = models.DecimalField(max_digits=100, decimal_places=2, default=0)

    COVERNOTE_TYPE_CHOICE=(
        ("GENERAL","General",),
        ("INLAND", "Inland"),
        ("EXPORT","Export"),
        ("OPEN","Open"),
        ("TRANSIT", "Transit"),
    )

    covernote_type = models.CharField(
        max_length=20,
        choices=COVERNOTE_TYPE_CHOICE,
        default="GENERAL"
    )
    insured_amount = models.DecimalField(max_digits=18, decimal_places=2)
    currency = models.CharField(max_length=5, choices=CURRENCY_CHOICES, default="USD")
    loading = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    tolerance = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    exchange_rate = models.DecimalField(max_digits=10, decimal_places=4, default=1)

    voyage_from = models.CharField(max_length=50, choices=COUNTRY_CHOICES)
    voyage_to = models.CharField(max_length=50, choices=COUNTRY_CHOICES)

    marine_rate = models.DecimalField(max_digits=6, decimal_places=4, default=0)



    def clean(self):
        if self.voyage_from == self.voyage_to:
            raise ValidationError("From & To cannot be same")

    def calculation_total_sum_insured(self):
        loading_amount = (self.insured_amount * self.loading) / Decimal("100")
        tolerance_amount = (self.insured_amount * self.tolerance) / Decimal("100")

        base = self.insured_amount + loading_amount + tolerance_amount
        self.total_sum_insured = round2(base * self.exchange_rate)

    def calculation_net_premium(self):
        self.net_premium = round2(
            self.total_sum_insured * self.marine_rate / Decimal("100")
        )

    def calculation_stamp_duty(self):
        si = self.total_sum_insured

        if si <= Decimal("100000"):
            self.stamp_duty = Decimal("10")
        else:
            remaining = si - Decimal("100000")
            slabs = (remaining / Decimal("100000")).quantize(Decimal("1."), rounding="ROUND_UP")
            self.stamp_duty = Decimal("20") + (slabs * Decimal("10"))

    def save(self, *args, **kwargs):
        self.calculation_total_sum_insured()
        self.calculation_net_premium()
        self.calculation_stamp_duty()
        self.calculate_total()
        super().save(*args, **kwargs)


# =====================================================
# MARINE HULL POLICY (UNCHANGED CORE)
# =====================================================

class HullRisk(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name


from decimal import Decimal
from django.db import models


class MarineHullPolicy(models.Model):

    TYPE_CHOICES = (
        ("ITC", "ITC"),
        ("TLO", "TLO"),
        ("DREDGER", "DREDGER"),
    )

    PAYMENT_MODE_CHOICES = (
        ("PREMIUM_VAT", "Premium + VAT"),
        ("PREMIUM_VAT_STAMP", "Premium + VAT + Stamp"),
        ("PREMIUM_ONLY", "Premium Only"),
    )

    # =========================
    # BASIC INFORMATION
    # =========================

    policy_no = models.CharField(max_length=50, unique=True)

    previous_policy_no = models.CharField(
        max_length=50,
        blank=True,
        null=True
    )

    issue_date = models.DateTimeField(default=timezone.now)

    period_from = models.DateField(default=timezone.now)

    period_to = models.DateField(default=timezone.now)

    quarter_no = models.PositiveIntegerField(default=1)

    # =========================
    # INSURED
    # =========================

    insured_name = models.CharField(max_length=255)

    insured_address = models.TextField()

    bank_name = models.CharField(
        max_length=255,
        blank=True
    )

    branch_name = models.CharField(
        max_length=255,
        blank=True
    )

    # =========================
    # VESSEL
    # =========================

    vessel_name = models.CharField(max_length=255)

    vessel_type = models.CharField(max_length=100)

    registration_no = models.CharField(
        max_length=100,
        blank=True
    )

    voyage_from = models.CharField(
        max_length=255,
        blank=True
    )

    voyage_to = models.CharField(
        max_length=255,
        blank=True
    )

    capacity = models.CharField(
        max_length=100,
        blank=True
    )

    when_where_built = models.CharField(
        max_length=255,
        blank=True
    )

    building_year = models.PositiveIntegerField(
        blank=True,
        null=True
    )

    rebuilding_year = models.PositiveIntegerField(
        blank=True,
        null=True
    )

    marine_hull_type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default="ITC"
    )

    # =========================
    # SUM INSURED
    # =========================

    hull_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    machinery_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    disbursement_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    total_sum_insured = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    # =========================
    # COVER DETAILS
    # =========================

    subject_matter_insured = models.TextField(
        blank=True
    )

    conditions_of_cover = models.TextField(
        blank=True
    )

    trading_limit = models.TextField(
        blank=True
    )

    subject_to = models.TextField(
        blank=True
    )

    extra_warranties = models.TextField(
        blank=True
    )

    # =========================
    # PREMIUM
    # =========================

    payment_mode = models.CharField(
        max_length=30,
        choices=PAYMENT_MODE_CHOICES,
        default="PREMIUM_VAT_STAMP"
    )

    rate = models.DecimalField(
        max_digits=10,
        decimal_places=4,
        default=0
    )

    discount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    special_discount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    premium = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    vat = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    stamp_duty = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    net_premium = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    # =========================
    # RECEIPT INFO
    # =========================

    mr_no = models.CharField(
        max_length=50,
        blank=True
    )

    mr_date = models.DateField(
        blank=True,
        null=True
    )

    cheque_no = models.CharField(
        max_length=50,
        blank=True
    )

    cheque_date = models.DateField(
        blank=True,
        null=True
    )

    # =========================
    # RISKS
    # =========================

    risks = models.ManyToManyField(
        HullRisk,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def save(self, *args, **kwargs):

        gross_premium = (
            self.total_sum_insured * self.rate
        ) / Decimal("100")

        self.premium = round(gross_premium, 2)

        self.premium -= (
            self.discount +
            self.special_discount
        )

        if self.payment_mode == "PREMIUM_ONLY":
            self.net_premium = self.premium

        elif self.payment_mode == "PREMIUM_VAT":
            self.net_premium = (
                self.premium +
                self.vat
            )

        else:
            self.net_premium = (
                self.premium +
                self.vat +
                self.stamp_duty
            )

        super().save(*args, **kwargs)

    def __str__(self):
        return self.policy_no

class MarineHullQuarter(models.Model):

    policy = models.ForeignKey(
        MarineHullPolicy,
        on_delete=models.CASCADE,
        related_name="quarters"
    )

    quarter_no = models.PositiveIntegerField()

    due_date = models.DateField()

    amount = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    paid = models.BooleanField(
        default=False
    )

    class Meta:
        unique_together = (
            "policy",
            "quarter_no",
        )

    def __str__(self):
        return f"{self.policy_no} - Q{self.quarter_no}"