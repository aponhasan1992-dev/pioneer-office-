from decimal import Decimal
from django.contrib import admin
from .models import (
    FirePolicy,
    FireRiskItem,
    FireEndorsement,
    MarineCoverNote,
    HullRisk,
    MarineHullPolicy, round2, MarineHullQuarter,
)


# =====================================================
# FIRE RISK INLINE
# =====================================================

class FireRiskItemInline(admin.TabularInline):
    model = FireRiskItem
    extra = 1
    fields = (
        "risk",
        "sum_insured",
        "rate",
        "premium",
        "loading",
        "fea",
        "ve",
        "discount",
        "special_discount",
    )
    readonly_fields = ("premium",)


# =====================================================
# FIRE POLICY ADMIN
# =====================================================

@admin.register(FirePolicy)
class FirePolicyAdmin(admin.ModelAdmin):

    list_display = (
        "policy_no",
        "group_name",
        "insured_name",
        "total_sum_insured",
        "net_premium",
        "vat_amount",
        "total_premium",
        "issue_date",
    )

    search_fields = (
        "policy_no",
        "insured_name",
    )

    list_filter = (
        "issue_date",
        "vat_exempted",
    )

    ordering = ("-issue_date",)

    date_hierarchy = "issue_date"

    inlines = [FireRiskItemInline]

    readonly_fields = (
        "total_sum_insured",
        "net_premium",
        "vat_amount",
        "total_premium",
    )

    fieldsets = (
        ("Policy Information", {
            "fields": (
                "policy_no",
                "group_name",
                "insured_name",
                "insured_address",
                "issue_date",
                "period_from",
                "period_to",
                "vat_exempted",
                "vat_rate",
            )
        }),

        ("Risk Summary", {
            "fields": (
                "total_sum_insured",
            )
        }),

        ("Premium Details", {
            "fields": (
                "net_premium",
                "vat_amount",
                "stamp_duty",
                "total_premium",
            )
        }),
    )

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)

        policy = form.instance

        # Recalculate totals from items
        items = policy.items.all()

        policy.total_sum_insured = sum(
            (i.sum_insured for i in items),
            Decimal("0")
        )

        policy.net_premium = sum(
            (i.premium for i in items),
            Decimal("0")
        )

        # VAT + Total
        policy.calculate_vat()
        policy.calculate_total()

        policy.save()


# =====================================================
# FIRE ENDORSEMENT ADMIN
# =====================================================

@admin.register(FireEndorsement)
class FireEndorsementAdmin(admin.ModelAdmin):

    list_display = (
        "endorsement_no",
        "firepolicy",
        "endorsement_type",
        "total_sum_insured",
        "additional_premium",
        "date",
    )

    search_fields = (
        "endorsement_no",
        "firepolicy__policy_no",
        "firepolicy__insured_name",
    )

    list_filter = (
        "endorsement_type",
        "date",
    )

    ordering = ("-date",)

    readonly_fields = (
        "endorsement_no",
        "date",
    )


# =====================================================
# MARINE COVER NOTE ADMIN
# =====================================================

@admin.register(MarineCoverNote)
class MarineCoverNoteAdmin(admin.ModelAdmin):

    list_display = (
        "policy_no",
        "group_name",
        "insured_name",
        "covernote_type",
        "voyage_from",
        "voyage_to",
        "currency",
        "insured_amount",
        "net_premium",
        "stamp_duty",
        "total_premium",
        "total_sum_insured",
    )

    search_fields = ("policy_no","group_name", "insured_name")

    list_filter = ("currency", "voyage_from", "voyage_to")

    ordering = ("-issue_date",)

    readonly_fields = (
        "net_premium",
        "vat_amount",
        "stamp_duty",
        "total_premium",
        "total_sum_insured",
    )

    fieldsets = (
        ("Basic Info", {
            "fields": (
                "policy_no",
                "group_name",
                "insured_name",
                "insured_address",
                "covernote_type",
                "issue_date",
                "period_from",
                "period_to",
            )
        }),

        ("Voyage Details", {
            "fields": (
                "voyage_from",
                "voyage_to",
                "currency",
                "insured_amount",
                "loading",
                "tolerance",
                "exchange_rate",
                "marine_rate",
            )
        }),

        ("Calculated Fields", {
            "fields": (
                "total_sum_insured",
                "net_premium",
                "vat_amount",
                "stamp_duty",
                "total_premium",
            )
        }),
    )


# =====================================================
# HULL RISK ADMIN
# =====================================================

@admin.register(HullRisk)
class HullRiskAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


# =====================================================
# MARINE HULL POLICY ADMIN
# =====================================================
from django.contrib import admin
from .models import MarineHullPolicy, MarineHullQuarter


class MarineHullQuarterInline(admin.TabularInline):
    model = MarineHullQuarter
    extra = 1


@admin.register(MarineHullPolicy)
class MarineHullPolicyAdmin(admin.ModelAdmin):

    list_display = (
        "policy_no",
        "insured_name",
        "vessel_name",
        "marine_hull_type",
        "total_sum_insured",
        "premium",
        "net_premium",
    )

    search_fields = (
        "policy_no",
        "insured_name",
        "vessel_name",
    )

    inlines = [MarineHullQuarterInline]


@admin.register(MarineHullQuarter)
class MarineHullQuarterAdmin(admin.ModelAdmin):

    list_display = (
        "policy",
        "quarter_no",
        "due_date",
        "amount",
        "paid",
    )

    def __str__(self):
        return f"{self.policy.policy_no} - Q{self.quarter_no}"