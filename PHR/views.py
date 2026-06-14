from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import (
    Bank,
    BankBranch,
    FirePolicy,
    MarineCoverNote,
)

from .forms import (
    BankForm,
    BankBranchForm,

    FirePolicyForm,
    FireRiskItemFormSet,

    MarineCoverNoteForm,
    MarineCoverNoteItemFormSet,
)


# =====================================================
# 🏦 BANK
# =====================================================
def bank_list(request):
    banks = Bank.objects.all()
    return render(request, "insurance/bank/list.html", {"banks": banks})


def bank_add(request):
    form = BankForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, "Bank added successfully.")
        return redirect("insurance:bank_list")

    return render(request, "insurance/bank/form.html", {"form": form})


def bank_edit(request, pk):
    bank = get_object_or_404(Bank, pk=pk)
    form = BankForm(request.POST or None, instance=bank)

    if form.is_valid():
        form.save()
        messages.success(request, "Bank updated successfully.")
        return redirect("insurance:bank_list")

    return render(request, "insurance/bank/form.html", {"form": form})


# =====================================================
# 🏢 BANK BRANCH
# =====================================================
def bank_branch_list(request):
    branches = BankBranch.objects.select_related("bank")
    return render(
        request,
        "insurance/bank_branch/list.html",
        {"branches": branches}
    )


def bank_branch_add(request):
    form = BankBranchForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, "Branch added successfully.")
        return redirect("insurance:bank_branch_list")

    return render(
        request,
        "insurance/bank_branch/form.html",
        {"form": form}
    )


def bank_branch_edit(request, pk):
    branch = get_object_or_404(BankBranch, pk=pk)

    form = BankBranchForm(
        request.POST or None,
        instance=branch
    )

    if form.is_valid():
        form.save()
        messages.success(request, "Branch updated successfully.")
        return redirect("insurance:bank_branch_list")

    return render(
        request,
        "insurance/bank_branch/form.html",
        {"form": form}
    )


# =====================================================
# 🔥 FIRE POLICY
# =====================================================
def firepolicy_add(request):
    form = FirePolicyForm(request.POST or None)
    formset = FireRiskItemFormSet(
        request.POST or None,
        prefix="items"
    )

    if form.is_valid() and formset.is_valid():

        policy = form.save()

        items = formset.save(commit=False)

        for item in items:
            item.policy = policy
            item.save()

        messages.success(
            request,
            "fire Policy created successfully."
        )

        return redirect("insurance:firepolicy_list")

    return render(
        request,
        "insurance/fire/form.html",
        {
            "form": form,
            "formset": formset
        }
    )


def firepolicy_list(request):
    policies = FirePolicy.objects.all()

    return render(
        request,
        "insurance/fire/list.html",
        {"policies": policies}
    )


# =====================================================
# 🚢 MARINE COVER NOTE
# =====================================================
def marine_covernote_add(request):
    form = MarineCoverNoteForm(request.POST or None)

    formset = MarineCoverNoteItemFormSet(
        request.POST or None,
        prefix="items"
    )

    if form.is_valid() and formset.is_valid():

        covernote = form.save()

        items = formset.save(commit=False)

        for item in items:
            item.policy = covernote
            item.save()

        messages.success(
            request,
            "Marine Cover Note created successfully."
        )

        return redirect("insurance:marine_covernote_list")

    return render(
        request,
        "insurance/marinecovernote/form.html",
        {
            "form": form,
            "formset": formset
        }
    )


def marine_covernote_list(request):
    notes = MarineCoverNote.objects.all()

    return render(
        request,
        "insurance/marinecovernote/list.html",
        {"notes": notes}
    )


from django.shortcuts import render

# Create your views here.
