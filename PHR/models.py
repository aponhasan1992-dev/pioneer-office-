from multiprocessing.managers import Namespace


from django.db import models

#   =======================================
    #Banks Name
#   =======================================


class Bank(models.Model):
    name = models.CharField(max_length=150, unique=True)

    short_name = models.CharField(max_length=50, blank=True, null=True)

    head_office_address = models.TextField(blank=True, null=True)

    website = models.URLField(blank=True, null=True)

    phone = models.CharField(max_length=30, blank=True, null=True)

    email = models.EmailField(blank=True, null=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name



class BankBranch(models.Model):
    bank = models.ForeignKey(
        Bank,
        on_delete=models.CASCADE,
        related_name="branches"
    )

    name = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)

    address = models.TextField()

    district = models.CharField(max_length=100, blank=True, null=True)
    division = models.CharField(max_length=100, blank=True, null=True)

    routing_number = models.CharField(max_length=50, blank=True, null=True)

    phone = models.CharField(max_length=30, blank=True, null=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.bank.name} - {self.name}"



#   =======================================
    #Branch Name
#   =======================================

class Branch(models.Model):
    name = models.CharField(max_length=150, unique=True)
    address = models.TextField()

    phone = models.CharField(max_length=100, blank=True, null=True)
    mobile = models.CharField(max_length=100, blank=True, null=True)

    email = models.EmailField(blank=True, null=True)
    alternate_email = models.EmailField(blank=True, null=True)
    web = models.CharField(max_length=150, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class BranchAddress(models.Model):
    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name="addresses"
    )

    address = models.TextField()
    is_primary = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.branch.name} Address"


# =====================================================
# 🔷 PRODUCT
# =====================================================
from django.db import models


class Product(models.TextChoices):
    FIRE = "FIRE", "fire"
    IAR = "IAR", "Industrial All Risk"
    PAR = "PAR", "Property All Risk"
    BURGLARY = "BURGLARY", "Burglary & House Breaking"

    MARINE_CARGO = "MARINE_CARGO", "Marine Cargo"
    MARINE_HULL = "MARINE_HULL", "Marine Hull"
    INLAND_TRANSIT = "INLAND_TRANSIT", "Inland Transit"

    MOTOR = "MOTOR", "Motor"
    MOTOR_CYCLE = "MOTOR_CYCLE", "Motor Cycle"

    CAR = "CAR", "Contractors All Risk"
    EAR = "EAR", "Erection All Risk"
    MB = "MB", "Machinery Breakdown"
    BPV = "BPV", "Boiler & Pressure Vessel"
    DOS = "DOS", "Deterioration of Stock"
    CPM = "CPM", "Contractors Plant & Machinery"

    LIABILITY = "LIABILITY", "Public Liability"
    PRODUCT_LIABILITY = "PRODUCT_LIABILITY", "Product Liability"
    PUBLIC_PRODUCT_LIABILITY = "PUBLIC_PRODUCT_LIABILITY", "Public & Product Liability"
    WORKMEN_COMP = "WORKMEN_COMP", "Workmen Compensation"

    PA = "PA", "Personal Accident"
    HEALTH = "HEALTH", "Health Insurance"
    TRAVEL = "TRAVEL", "Travel Insurance"

    MONEY = "MONEY", "Money Insurance"
    CASH_TRANSIT = "CASH_TRANSIT", "Cash in Transit"
    CASH_SAFE = "CASH_SAFE", "Cash in Safe"
    CASH_PREMISES = "CASH_PREMISES", "Cash in Premises"
    CASH_COUNTER = "CASH_COUNTER", "Cash on Counter"

    BANKERS_BLANKET = "BANKERS_BLANKET", "Bankers Blanket"
    BANK_LOCKER = "BANK_LOCKER", "Bank Locker"
    AGENT_BANKING = "AGENT_BANKING", "Agent Banking"
    FIDELITY = "FIDELITY", "Fidelity Insurance"

    GOODS_TRANSIT = "GOODS_TRANSIT", "Goods in Transit"
    ALL_RISK = "ALL_RISK", "All Risk Policy"


class PolicyType(models.TextChoices):
        # =========================
        # Property Insurance
        # =========================
        FIRE = "FIRE", "fire"
        IAR = "IAR", "Industrial All Risk"
        PAR = "PAR", "Property All Risk"
        BURGLARY = "BURGLARY", "Burglary & House Breaking"

        # =========================
        # Marine Insurance
        # =========================
        MARINE_CARGO = "MARINE_CARGO", "Marine Cargo"
        MARINE_HULL = "MARINE_HULL", "Marine Hull"
        INLAND_TRANSIT = "INLAND_TRANSIT", "Inland Transit"

        # =========================
        # Motor Insurance
        # =========================
        MOTOR = "MOTOR", "Motor"
        MOTOR_CYCLE = "MOTOR_CYCLE", "Motor Cycle"

        # =========================
        # Engineering Insurance
        # =========================
        CAR = "CAR", "Contractors All Risk"
        EAR = "EAR", "Erection All Risk"
        MB = "MB", "Machinery Breakdown"
        BPV = "BPV", "Boiler & Pressure Vessel"
        DOS = "DOS", "Deterioration of Stock"
        CPM = "CPM", "Contractors Plant & Machinery"

        # =========================
        # Liability Insurance
        # =========================
        LIABILITY = "LIABILITY", "Public Liability"
        PRODUCT_LIABILITY = "PRODUCT_LIABILITY", "Product Liability"
        PUBLIC_PRODUCT_LIABILITY = "PUBLIC_PRODUCT_LIABILITY", "Public & Product Liability"
        WORKMEN_COMP = "WORKMEN_COMP", "Workmen Compensation"

        # =========================
        # Personal Insurance
        # =========================
        PERSONAL_ACCIDENT = "PA", "Personal Accident"
        HEALTH = "HEALTH", "Health Insurance"
        TRAVEL = "TRAVEL", "Travel Insurance"

        # =========================
        # Money Insurance
        # =========================
        MONEY = "MONEY", "Money Insurance"
        CASH_TRANSIT = "CASH_TRANSIT", "Cash in Transit"
        CASH_SAFE = "CASH_SAFE", "Cash in Safe"
        CASH_PREMISES = "CASH_PREMISES", "Cash in Premises"
        CASH_COUNTER = "CASH_COUNTER", "Cash on Counter"

        # =========================
        # Banking / Financial
        # =========================
        BANKERS_BLANKET = "BANKERS_BLANKET", "Bankers Blanket"
        BANK_LOCKER = "BANK_LOCKER", "Bank Locker"
        AGENT_BANKING = "AGENT_BANKING", "Agent Banking"
        FIDELITY = "FIDELITY", "Fidelity Insurance"

        # =========================
        # Transit / Misc
        # =========================
        GOODS_TRANSIT = "GOODS_TRANSIT", "Goods in Transit"
        ALL_RISK = "ALL_RISK", "All Risk Policy"


# =====================================================
# 🔷 RISK
# =====================================================
class Risk(models.Model):

    RISK_CHOICES = [
        ("WAR", "War"),
        ("SRCC", "SRCC"),
        ("WAR_SRCC", "War & SRCC"),
        ("FIRE", "fire"),
        ("RSD", "R & SD"),
        ("FL", "fire & Lightning including Explosion"),
        ("RIOT", "Riot"),
        ("NW", "Night Works"),
        ("AD", "Armed Damage"),
        ("CC", "Civil Commotion"),
        ("EXP", "Explosion"),
        ("IMPACT", "Impact Damage"),
        ("LAND", "Land"),
        ("FE", "fire & Explosion"),
        ("AP", "Allied Perils"),


    ]

    name = models.CharField(max_length=20, choices=RISK_CHOICES, unique=True)

    def __str__(self):
        return self.get_name_display()


# =====================================================
# 🔷 RATE MASTER
# =====================================================
class RateMaster(models.Model):
    product = models.CharField(max_length=30, choices=Product.choices)
    risk = models.ForeignKey(Risk, on_delete=models.CASCADE)
    rate = models.DecimalField(max_digits=6, decimal_places=2)

    class Meta:
        unique_together = ("product", "risk")

    def __str__(self):
        return f"{self.get_product_display()} | {self.risk} | {self.rate}"


# =====================================================
# 🔥 FIRE POLICY
# =====================================================
class FirePolicy(models.Model):
    product = models.CharField(max_length=30, choices=Product.choices)

    start_date = models.DateField()
    end_date = models.DateField()

    total_sum_insured = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)
    total_premium = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)

    def calculate_totals(self):
        items = self.items.all()
        return {
            "si": sum(i.total_sum_insured or 0 for i in items),
            "premium": sum(i.premium or 0 for i in items),
        }

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        totals = self.calculate_totals()
        FirePolicy.objects.filter(pk=self.pk).update(
            total_sum_insured=totals["si"],
            total_premium=totals["premium"]
        )

    def __str__(self):
        return f"fire Policy #{self.id}"


# =====================================================
# 🔥 FIRE RISK ITEM
# =====================================================
class FireRiskItem(models.Model):
    policy = models.ForeignKey(FirePolicy, on_delete=models.CASCADE, related_name="items")
    risk = models.ForeignKey(Risk, on_delete=models.CASCADE)

    sum_insured = models.DecimalField(max_digits=12, decimal_places=2)
    rate = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    premium = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    def save(self, *args, **kwargs):

        if self.rate is None:
            rate_obj = RateMaster.objects.filter(
                product=self.policy.product,
                risk=self.risk
            ).first()

            if rate_obj:
                self.rate = rate_obj.rate

        if self.sum_insured and self.rate:
            self.premium = (self.sum_insured * self.rate) / 100

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.policy} - {self.risk}"


# =====================================================
# 🚢 MARINE COVER NOTE
# =====================================================
class MarineCoverNote(models.Model):
    product = models.CharField(max_length=30, choices=[
        ("MARINE_CARGO", "Marine Cargo"),
        ("MARINE_HULL", "Marine Hull"),
        ("INLAND_TRANSIT", "Inland Transit"),
    ])

    cover_note_no = models.CharField(max_length=50, unique=True)

    voyage_from = models.CharField(max_length=100)
    voyage_to = models.CharField(max_length=100)

    start_date = models.DateField()
    end_date = models.DateField()

    total_sum_insured = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)
    total_premium = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)

    def calculate_totals(self):
        items = self.items.all()
        return {
            "si": sum(i.total_sum_insured or 0 for i in items),
            "premium": sum(i.premium or 0 for i in items),
        }

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        totals = self.calculate_totals()
        MarineCoverNote.objects.filter(pk=self.pk).update(
            total_sum_insured=totals["si"],
            total_premium=totals["premium"]
        )

    def __str__(self):
        return self.cover_note_no


# =====================================================
# 🚢 MARINE ITEMS
# =====================================================
class MarineCoverNoteItem(models.Model):
    policy = models.ForeignKey(MarineCoverNote, on_delete=models.CASCADE, related_name="items")
    risk = models.ForeignKey(Risk, on_delete=models.CASCADE)

    sum_insured = models.DecimalField(max_digits=12, decimal_places=2)
    rate = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    premium = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    def save(self, *args, **kwargs):

        if self.rate is None:
            rate_obj = RateMaster.objects.filter(
                product=self.policy.product,
                risk=self.risk
            ).first()

            if rate_obj:
                self.rate = rate_obj.rate

        if self.sum_insured and self.rate:
            self.premium = (self.sum_insured * self.rate) / 100

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.policy.cover_note_no} - {self.risk}"