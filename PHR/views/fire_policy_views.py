from django.shortcuts import render, redirect
from ..models import FirePolicy
from ..forms import FirePolicyForm, FireRiskItemFormSet


def firepolicy_list(request):
    policies = FirePolicy.objects.all()
    return render(
        request,
        "PHR/fire/list.html",
        {"policies": policies}
    )


def firepolicy_add(request):
    form = FirePolicyForm(request.POST or None)
    formset = FireRiskItemFormSet(request.POST or None)

    if form.is_valid() and formset.is_valid():
        policy = form.save()

        items = formset.save(commit=False)
        for item in items:
            item.policy = policy
            item.save()

        return redirect("PHR:firepolicy_list")

    return render(
        request,
        "PHR/fire/form.html",
        {
            "form": form,
            "formset": formset
        }
    )