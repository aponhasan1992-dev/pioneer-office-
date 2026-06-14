# =========================
# Django Core
# =========================
from django.shortcuts import render, get_object_or_404, redirect
from django.template.loader import render_to_string
from django.urls import reverse, reverse_lazy
from django.db import transaction
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
from django.http import HttpResponse
from django.shortcuts import get_object_or_404

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)



# =========================
# Auth
# =========================
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import UserCreationForm

# =========================
# Class Based Views
# =========================
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)

# =========================
# PDF / Excel
# =========================
from weasyprint import HTML
import pandas as pd

# =========================
# Models
# =========================
from .models import (
    FirePolicy,
    FireEndorsement,
    MarineCoverNote,
    MarineHullPolicy,
)
from .models import MarineHullPolicy
from .forms import MarineHullPolicyForm
# =========================
# Forms
# =========================
from .forms import (
    FirePolicyForm,
    FireEndorsementForm,
    MarineCoverNoteForm,
    MarineHullPolicyForm,
    FireRiskItemFormSet,
)

# =====================================================
# AUTH
# =====================================================

class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = "signup.html"
    success_url = reverse_lazy("login")


class CustomLoginView(LoginView):
    template_name = "login.html"

    def get_success_url(self):
        return reverse_lazy("insurance:dashboard")


# =====================================================
# DASHBOARD
# =====================================================

@login_required
def dashboard_view(request):
    return render(request, "dashboard.html", {
        "fire_policy": FirePolicy.objects.count(),
        "endorsement": FireEndorsement.objects.count(),
        "marine_covernote": MarineCoverNote.objects.count(),
        "marine_hull": MarineHullPolicy.objects.count(),
        "today": timezone.now().date(),
    })


# =====================================================
# FIRE POLICY LIST (FILTER + SEARCH)
# =====================================================

def firepolicy_list(request):
    tab = request.GET.get("tab", "all")
    query = request.GET.get("q", "")

    policies = FirePolicy.objects.all()
    today = timezone.now().date()

    if tab == "today":
        policies = policies.filter(issue_date=today)

    elif tab == "month":
        policies = policies.filter(issue_date__gte=today.replace(day=1))

    if query:
        policies = policies.filter(
            Q(policy_no__icontains=query) |
            Q(insured_name__icontains=query)
        )

    return render(request, "fire/firepolicy_list.html", {
        "policies": policies,
        "tab": tab,
        "query": query,
        "total_today": FirePolicy.objects.filter(issue_date=today).count(),
        "total_month": FirePolicy.objects.filter(issue_date__gte=today.replace(day=1)).count(),
        "total_all": FirePolicy.objects.count(),
    })


# =====================================================
# FIRE POLICY
# =====================================================

class FirePolicyListView(LoginRequiredMixin, ListView):
    model = FirePolicy
    template_name = "fire/firepolicy_list.html"
    context_object_name = "records"

class FirePolicyCreateView(LoginRequiredMixin, CreateView):
    model = FirePolicy
    form_class = FirePolicyForm
    template_name = "fire/firepolicy_form.html"
    success_url = reverse_lazy("insurance:firepolicy_list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        if self.request.POST:
            context["formset"] = FireRiskItemFormSet(self.request.POST)
        else:
            context["formset"] = FireRiskItemFormSet()

        context["sections"] = {
            "Basic Info": ["policy_no", "insured_name", "issue_date"],
            "Premium Info": ["rate", "net_premium", "total_premium"],
        }
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context["formset"]

        self.object = form.save()

        if formset.is_valid():
            formset.instance = self.object
            formset.save()

        return super().form_valid(form)


def firepolicy_update(request, pk):
    policy = get_object_or_404(FirePolicy, pk=pk)

    if request.method == "POST":
        form = FirePolicyForm(request.POST, instance=policy)
        if form.is_valid():
            form.save()
            return redirect("insurance:firepolicy_list")
    else:
        form = FirePolicyForm(instance=policy)

    return render(request, "fire/firepolicy_form.html", {
        "form": form,
        "formset": FireRiskItemFormSet(instance=policy),
        "sections": {
            "Basic Info": ["policy_no", "insured_name", "issue_date"],
            "Premium Info": ["sum_insured", "rate", "net_premium", "total_premium"],
        }
    })

class FirePolicyDeleteView(LoginRequiredMixin, DeleteView):
    model = FirePolicy
    template_name = "fire/confirm_delete.html"
    success_url = reverse_lazy("insurance:firepolicy_list")


class FirePolicyDetailView(LoginRequiredMixin, DetailView):
    model = FirePolicy
    template_name = "fire/firepolicy_detail.html"
    context_object_name = "firepolicy"


# =====================================================
# FIRE ENDORSEMENT
# =====================================================

class FireEndorsementListView(LoginRequiredMixin, ListView):
    model = FireEndorsement
    template_name = "endorsement/fire_endorsement_list.html"

    def get_queryset(self):
        pk = self.kwargs.get("firepolicy_pk")
        return FireEndorsement.objects.filter(firepolicy_id=pk) if pk else FireEndorsement.objects.all()


class FireEndorsementCreateView(LoginRequiredMixin, CreateView):
    model = FireEndorsement
    form_class = FireEndorsementForm
    template_name = "endorsement/fire_endorsement_form.html"

    def dispatch(self, request, *args, **kwargs):
        self.firepolicy = get_object_or_404(FirePolicy, pk=kwargs["firepolicy_pk"])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.firepolicy = self.firepolicy
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("insurance:fire_endorsement_list")


class FireEndorsementUpdateView(LoginRequiredMixin, UpdateView):
    model = FireEndorsement
    form_class = FireEndorsementForm
    template_name = "endorsement/fire_endorsement_form.html"

    def get_success_url(self):
        return reverse_lazy("insurance:fire_endorsement_list")


class FireEndorsementDeleteView(LoginRequiredMixin, DeleteView):
    model = FireEndorsement
    template_name = "endorsement/fire_endorsement_confirm_delete.html"

    def get_success_url(self):
        return reverse_lazy("insurance:fire_endorsement_list")


class FireEndorsementDetailView(LoginRequiredMixin, DetailView):
    model = FireEndorsement
    template_name = "endorsement/fire_endorsement_detail.html"
    context_object_name = "record"


# =====================================================
# MARINE COVER NOTE
# =====================================================

class MarineCoverNoteListView(LoginRequiredMixin, ListView):
    model = MarineCoverNote
    template_name = "marine/marinecovernote_list.html"
    context_object_name = "marinecovernotes"


class MarineCoverNoteCreateView(LoginRequiredMixin, CreateView):
    model = MarineCoverNote
    form_class = MarineCoverNoteForm
    template_name = "marine/marinecovernote_form.html"
    success_url = reverse_lazy("insurance:marinecovernote_list")

    def form_valid(self, form):
        obj = form.save()

        if hasattr(obj, "calculation_total_sum_insured"):
            obj.total_sum_insured = obj.calculation_total_sum_insured()
        if hasattr(obj, "calculation_net_premium"):
            obj.net_premium = obj.calculation_net_premium()
        if hasattr(obj, "calculation_stamp_duty"):
            obj.stamp_duty = obj.calculation_stamp_duty()

        obj.save()
        messages.success(self.request, "Created successfully")
        return redirect(self.success_url)


class MarineCoverNoteUpdateView(LoginRequiredMixin, UpdateView):
    model = MarineCoverNote
    form_class = MarineCoverNoteForm
    template_name = "marine/marinecovernote_form.html"
    success_url = reverse_lazy("insurance:marinecovernote_list")


class MarineCoverNoteDeleteView(LoginRequiredMixin, DeleteView):
    model = MarineCoverNote
    template_name = "marine/marinecovernote_confirm_delete.html"
    success_url = reverse_lazy("insurance:marinecovernote_list")


class MarineCoverNoteDetailView(LoginRequiredMixin, DetailView):
    model = MarineCoverNote
    template_name = "marine/marinecovernote_detail.html"
    context_object_name = "covernote"


# =====================================================
# MARINE HULL
# =====================================================


class MarineHullPolicyListView(LoginRequiredMixin, ListView):
    model = MarineHullPolicy
    template_name = "marinehull/marine_hull_policy_list.html"
    context_object_name = "policies"


class MarineHullPolicyDetailView(LoginRequiredMixin, DetailView):
    model = MarineHullPolicy
    template_name = "marinehull/marine_hull_policy_detail.html"
    context_object_name = "policy"


class MarineHullPolicyCreateView(LoginRequiredMixin, CreateView):
    model = MarineHullPolicy
    form_class = MarineHullPolicyForm
    template_name = "marinehull/marine_hull_policy_form.html"
    success_url = reverse_lazy("insurance:marine_hull_policy_list")

    def form_valid(self, form):
        messages.success(self.request, "Created Successfully")
        return super().form_valid(form)


class MarineHullPolicyUpdateView(LoginRequiredMixin, UpdateView):
    model = MarineHullPolicy
    form_class = MarineHullPolicyForm
    template_name = "marinehull/marine_hull_policy_form.html"
    success_url = reverse_lazy("insurance:marine_hull_policy_list")

    def form_valid(self, form):
        messages.success(self.request, "Updated Successfully")
        return super().form_valid(form)


class MarineHullPolicyDeleteView(LoginRequiredMixin, DeleteView):
    model = MarineHullPolicy
    template_name = "marinehull/confirm_delete.html"
    success_url = reverse_lazy("insurance:marine_hull_policy_list")

    def form_valid(self, form):
        messages.success(self.request, "Deleted Successfully")
        return super().form_valid(form)

# =====================================================
# PDF SERVICE
# =====================================================

class PDFService:
    @staticmethod
    def render(template, context, request=None):
        html = render_to_string(template, context)
        return HTML(string=html, base_url=request.build_absolute_uri("/") if request else None).write_pdf()


# =====================================================
# EXCEL EXPORT
# =====================================================

def firepolicy_export_excel(request):
    data = FirePolicy.objects.values(
        "policy_no", "insured_name", "issue_date",
        "net_premium", "total_premium"
    )

    df = pd.DataFrame(list(data))

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = 'attachment; filename="fire_policies.xlsx"'

    df.to_excel(response, index=False)
    return response



def firepolicy_export_pdf(request):
    policies = FirePolicy.objects.all()

    html_string = render_to_string(
        "pdf/fire/firepolicy_pdf.html",
        {"policies": policies}
    )

    pdf = HTML(string=html_string).write_pdf()

    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="fire_policies.pdf"'

    return response


def fire_endorsement_list_all(request):
    return render(request, 'endorsement/fire_endorsement_list_all.html')



@login_required
def firepolicy_pdf(request, pk, copy_type):
    policy = get_object_or_404(FirePolicy, pk=pk)

    html_string = render_to_string(
        "pdf/fire/firepolicy_pdf.html",
        {
            "policy": policy,
            "copy_type": copy_type,
        }
    )

    pdf = HTML(string=html_string).write_pdf()

    return HttpResponse(pdf, content_type="application/pdf")


@login_required
def fire_endorsement_pdf(request, pk, copy_type):
    endorsement = get_object_or_404(FireEndorsement, pk=pk)

    html_string = render_to_string(
        "pdf/fire_endorsement_pdf.html",
        {
            "endorsement": endorsement,
            "copy_type": copy_type,
        }
    )

    pdf = HTML(string=html_string).write_pdf()

    return HttpResponse(pdf, content_type="application/pdf")

@login_required
def marinecovernote_pdf(request, pk):
    covernote = get_object_or_404(MarineCoverNote, pk=pk)

    html_string = render_to_string(
        "pdf/marinecovernote/marinecovernote_pdf.html",
        {"covernote": covernote}
    )

    pdf = HTML(string=html_string).write_pdf()

    return HttpResponse(pdf, content_type="application/pdf")

@login_required
def marine_hull_policy_pdf(request, pk):
    policy = get_object_or_404(MarineHullPolicy, pk=pk)

    html = render_to_string(
        "pdf/marine_hull_policy_pdf.html",
        {"policy": policy}
    )

    pdf = HTML(string=html).write_pdf()

    return HttpResponse(pdf, content_type="application/pdf")


