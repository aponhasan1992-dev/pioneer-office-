from django import forms
from django.forms import inlineformset_factory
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
# 🏦 BANK FORM
# =====================================================
class BankForm(forms.ModelForm):
    class Meta:
        model = Bank
        fields = "__all__"


# =====================================================
# 🏢 BANK BRANCH FORM
# =====================================================
class BankBranchForm(forms.ModelForm):
    class Meta:
        model = BankBranch
        fields = "__all__"

    def clean_code(self):
        code = self.cleaned_data.get("code")

        if BankBranch.objects.filter(code=code).exists():
            raise forms.ValidationError("Branch code already exists.")

        return code


# =====================================================
# 🔷 RISK FORM
# =====================================================
class RiskForm(forms.ModelForm):
    class Meta:
        model = Risk
        fields = "__all__"


# =====================================================
# 🔷 RATE MASTER FORM
# =====================================================
class RateMasterForm(forms.ModelForm):
    class Meta:
        model = RateMaster
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get("product")
        risk = cleaned_data.get("risk")

        if RateMaster.objects.filter(product=product, risk=risk).exists():
            raise forms.ValidationError("Rate already exists for this product + risk.")

        return cleaned_data


# =====================================================
# 🔥 FIRE POLICY FORM
# =====================================================
class FirePolicyForm(forms.ModelForm):
    class Meta:
        model = FirePolicy
        fields = "__all__"


# =====================================================
# 🔥 FIRE RISK ITEM FORM
# =====================================================
class FireRiskItemForm(forms.ModelForm):
    class Meta:
        model = FireRiskItem
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()
        sum_insured = cleaned_data.get("sum_insured")

        if sum_insured and sum_insured <= 0:
            raise forms.ValidationError("Sum insured must be greater than zero.")

        return cleaned_data


# 🔥 Inline Formset (Multiple Risk Entry)
FireRiskItemFormSet = inlineformset_factory(
    FirePolicy,
    FireRiskItem,
    form=FireRiskItemForm,
    extra=1,
    can_delete=True
)


# =====================================================
# 🚢 MARINE COVER NOTE FORM
# =====================================================
class MarineCoverNoteForm(forms.ModelForm):
    class Meta:
        model = MarineCoverNote
        fields = "__all__"


# =====================================================
# 🚢 MARINE ITEM FORM
# =====================================================
class MarineCoverNoteItemForm(forms.ModelForm):
    class Meta:
        model = MarineCoverNoteItem
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()
        sum_insured = cleaned_data.get("sum_insured")

        if sum_insured and sum_insured <= 0:
            raise forms.ValidationError("Sum insured must be greater than zero.")

        return cleaned_data


# 🚢 Inline Formset
MarineCoverNoteItemFormSet = inlineformset_factory(
    MarineCoverNote,
    MarineCoverNoteItem,
    form=MarineCoverNoteItemForm,
    extra=1,
    can_delete=True
)