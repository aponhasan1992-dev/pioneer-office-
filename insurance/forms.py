from decimal import Decimal
from django import forms
from django.forms import inlineformset_factory
from django.core.exceptions import ValidationError

from .models import (
    FirePolicy,
    FireRiskItem,
    FireEndorsement,
    MarineCoverNote,
    MarineHullPolicy,
)

# =====================================================
# VALIDATION SERVICE
# =====================================================

class ValidationService:

    @staticmethod
    def validate_positive(value, message="Must be greater than 0"):
        if value is None or value <= Decimal("0"):
            raise ValidationError(message)
        return value

    @staticmethod
    def validate_non_negative(value, message="Cannot be negative"):
        if value is None or value < Decimal("0"):
            raise ValidationError(message)
        return value

# =====================================================
# FIRE POLICY FORM
# =====================================================
class FirePolicyForm(forms.ModelForm):

    class Meta:
        model = FirePolicy
        fields = "__all__"
        exclude = (
            "total_sum_insured",
            "net_premium",
            "vat_amount",
            "total_premium",
        )



        widgets = {
            "issue_date": forms.DateInput(attrs={"type": "date"}),
            "period_from": forms.DateInput(attrs={"type": "date"}),
            "period_to": forms.DateInput(attrs={"type": "date"}),
            "insured_address": forms.Textarea(attrs={"rows": 2}),
        }

    def clean(self):
        cleaned = super().clean()

        issue = cleaned.get("issue_date")
        frm = cleaned.get("period_from")
        to = cleaned.get("period_to")

        if issue and frm and frm < issue:
            raise ValidationError("Period From cannot be before Issue Date")

        if frm and to and to < frm:
            raise ValidationError("Period To cannot be before Period From")

        return cleaned

# =====================================================
# FIRE RISK ITEM FORM
# =====================================================
class FireRiskItemForm(forms.ModelForm):

    class Meta:
        model = FireRiskItem
        fields = ["risk", "sum_insured", "rate"]

        widgets = {
            "sum_insured": forms.NumberInput(attrs={"step": "0.01"}),
            "rate": forms.NumberInput(attrs={"step": "0.0001"}),
        }

    def clean_sum_insured(self):
        value = self.cleaned_data.get("sum_insured")
        if value is None or value <= 0:
            raise ValidationError("Sum insured must be greater than 0")
        return value

    def clean_rate(self):
        value = self.cleaned_data.get("rate")
        if value is None or value <= 0:
            raise ValidationError("Rate must be greater than 0")
        return value

# =====================================================
# FIRE RISK FORMSET
# =====================================================

FireRiskItemFormSet = inlineformset_factory(
    FirePolicy,
    FireRiskItem,
    form=FireRiskItemForm,
    extra=1,
    can_delete=True
)

# =====================================================
# FIRE ENDORSEMENT FORM
# =====================================================
class FireEndorsementForm(forms.ModelForm):

    class Meta:
        model = FireEndorsement
        fields = [
            "firepolicy",
            "endorsement_no",
            "endorsement_type",
            "narration",
            "total_sum_insured",
            "additional_premium",
        ]

    def clean(self):
        cleaned = super().clean()

        etype = cleaned.get("endorsement_type")
        amount = cleaned.get("additional_premium") or Decimal("0")

        if etype == "ADDITIONAL" and amount <= 0:
            raise ValidationError("Additional must have positive premium")

        if etype == "CANCELLATION" and amount < 0:
            raise ValidationError("Cancellation amount invalid")

        if etype == "CORRECTION" and amount == 0:
            raise ValidationError("Correction must change value")

        return cleaned




# =====================================================
# MARINE COVER NOTE FORM
# =====================================================

class MarineCoverNoteForm(forms.ModelForm):

    class Meta:
        model = MarineCoverNote
        fields = "__all__"
        exclude = (
            "net_premium",
            "vat_amount",
            "stamp_duty",
            "total_premium",
            "total_sum_insured",
        )


        widgets = {
            "issue_date": forms.DateInput(attrs={"type": "date"}),
            "period_from": forms.DateInput(attrs={"type": "date"}),
            "period_to": forms.DateInput(attrs={"type": "date"}),
            "insured_address": forms.Textarea(attrs={"rows": 2}),
        }

    def clean(self):
        cleaned = super().clean()

        insured_amount = cleaned.get("insured_amount")
        if insured_amount:
            ValidationService.validate_positive(
                insured_amount,
                "Insured amount must be greater than 0"
            )

        frm = cleaned.get("period_from")
        to = cleaned.get("period_to")

        if frm and to and to < frm:
            raise ValidationError("Period To cannot be earlier than Period From")

        voyage_from = cleaned.get("voyage_from")
        voyage_to = cleaned.get("voyage_to")

        if voyage_from and voyage_to and voyage_from == voyage_to:
            raise ValidationError("Voyage From and To cannot be same")



        return cleaned


# =====================================================
# MARINE HULL POLICY FORM
# =====================================================

from django import forms
from django.core.exceptions import ValidationError


class MarineHullPolicyForm(forms.ModelForm):

    class Meta:
        model = MarineHullPolicy
        fields = "__all__"

        widgets = {
            "insured_address": forms.Textarea(attrs={"rows": 3}),
            "premium": forms.NumberInput(attrs={"readonly": True}),
            "net_premium": forms.NumberInput(attrs={"readonly": True}),
        }

    def clean(self):
        cleaned_data = super().clean()

        period_from = cleaned_data.get("period_from")
        period_to = cleaned_data.get("period_to")

        # ⚠️ Only if these fields exist in your model
        if period_from and period_to and period_from > period_to:
            raise ValidationError(
                "Period To must be greater than or equal to Period From."
            )

        return cleaned_data