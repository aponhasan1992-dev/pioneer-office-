from django.shortcuts import render, redirect, get_object_or_404
from ..models import Bank
from ..forms import BankForm


def bank_list(request):
    banks = Bank.objects.all()
    return render(request, "PHR/bank/list.html", {"banks": banks})


def bank_add(request):
    form = BankForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect("PHR:bank_list")

    return render(request, "PHR/bank/form.html", {"form": form})


def bank_edit(request, pk):
    bank = get_object_or_404(Bank, pk=pk)

    form = BankForm(request.POST or None, instance=bank)

    if form.is_valid():
        form.save()
        return redirect("PHR:bank_list")

    return render(request, "PHR/bank/form.html", {"form": form})