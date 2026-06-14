from django.contrib import admin
from .models import (
    Bank,
    BankBranch,
    Risk,
    RateMaster,
    FirePolicy,
    FireRiskItem,
    MarineCoverNote,
    MarineCoverNoteItem,
)


# =====================================================
# 🏦 BANK ADMIN
# =====================================================
class BankBranchInline(admin.TabularInline):
    model = BankBranch
    extra = 1
    fields = (
        "name",
        "code",
        "district",
        "division",
        "routing_number",
        "is_active",
    )


@admin.register(Bank)
class BankAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "short_name",
        "phone",
        "email",
        "is_active",
    )

    search_fields = (
        "name",
        "short_name",
        "phone",
        "email",
    )

    list_filter = (
        "is_active",
    )

    inlines = [BankBranchInline]


# =====================================================
# 🏢 BANK BRANCH ADMIN
# =====================================================
@admin.register(BankBranch)
class BankBranchAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "bank",
        "code",
        "district",
        "division",
        "routing_number",
        "is_active",
    )

    search_fields = (
        "name",
        "code",
        "bank__name",
        "district",
    )

    list_filter = (
        "bank",
        "district",
        "division",
        "is_active",
    )
# =====================================================
# 🔷 RISK ADMIN
# =====================================================
@admin.register(Risk)
class RiskAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


# =====================================================
# 🔷 RATE MASTER ADMIN
# =====================================================
@admin.register(RateMaster)
class RateMasterAdmin(admin.ModelAdmin):
    list_display = ("product", "risk", "rate")
    list_filter = ("product",)
    search_fields = ("risk__name",)


# =====================================================
# 🔥 FIRE POLICY INLINE
# =====================================================
class FireRiskItemInline(admin.TabularInline):
    model = FireRiskItem
    extra = 1
    fields = ("risk", "sum_insured", "rate", "premium")
    readonly_fields = ("premium",)


# =====================================================
# 🔥 FIRE POLICY ADMIN
# =====================================================
@admin.register(FirePolicy)
class FirePolicyAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "product",
        "start_date",
        "end_date",
        "total_sum_insured",
        "total_premium",
    )

    list_filter = ("product", "start_date")
    inlines = [FireRiskItemInline]
    readonly_fields = ("total_sum_insured", "total_premium")


# =====================================================
# 🚢 MARINE COVER NOTE INLINE ITEMS
# =====================================================
class MarineCoverNoteItemInline(admin.TabularInline):
    model = MarineCoverNoteItem
    extra = 1
    fields = ("risk", "sum_insured", "rate", "premium")
    readonly_fields = ("premium",)


# =====================================================
# 🚢 MARINE COVER NOTE ADMIN
# =====================================================
@admin.register(MarineCoverNote)
class MarineCoverNoteAdmin(admin.ModelAdmin):

    list_display = (
        "cover_note_no",
        "product",
        "voyage_from",
        "voyage_to",
        "start_date",
        "end_date",
        "total_sum_insured",
        "total_premium",
    )

    list_filter = ("product", "start_date", "end_date")
    search_fields = ("cover_note_no", "voyage_from", "voyage_to")

    inlines = [MarineCoverNoteItemInline]

    readonly_fields = ("total_sum_insured", "total_premium")


# =====================================================
# 🚢 MARINE ITEM ADMIN (OPTIONAL)
# =====================================================
@admin.register(MarineCoverNoteItem)
class MarineCoverNoteItemAdmin(admin.ModelAdmin):

    list_display = (
        "policy",
        "risk",
        "sum_insured",
        "rate",
        "premium",
    )

    list_filter = ("risk",)
    search_fields = ("policy__cover_note_no",)