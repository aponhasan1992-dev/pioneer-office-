from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

from .views import (
    CustomLoginView,
    SignUpView,

    firepolicy_list,
    FirePolicyCreateView,
    firepolicy_update,
    FirePolicyDeleteView,
    FirePolicyDetailView,

    FireEndorsementListView,
    FireEndorsementCreateView,
    FireEndorsementUpdateView,
    FireEndorsementDeleteView,
    FireEndorsementDetailView,

    MarineCoverNoteListView,
    MarineCoverNoteCreateView,
    MarineCoverNoteUpdateView,
    MarineCoverNoteDeleteView,
    MarineCoverNoteDetailView, MarineHullPolicyUpdateView,

)

app_name = "insurance"

urlpatterns = [

    # ================= AUTH =================
    path("signup/", SignUpView.as_view(), name="signup"),
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(next_page="insurance:login"), name="logout"),

    # ================= DASHBOARD =================
    path("", views.dashboard_view, name="dashboard"),

    # ================= FIRE =================
    path("fire/", firepolicy_list, name="firepolicy_list"),
    path("fire/add/", FirePolicyCreateView.as_view(), name="firepolicy_create"),
    path("fire/<int:pk>/", FirePolicyDetailView.as_view(), name="firepolicy_detail"),
    path("fire/<int:pk>/edit/", firepolicy_update, name="firepolicy_edit"),
    path("fire/<int:pk>/update/", views.firepolicy_update, name="firepolicy_update"),
    path("fire/<int:pk>/delete/", FirePolicyDeleteView.as_view(), name="firepolicy_delete"),


    # EXPORT
    path("fire/export/pdf/", views.firepolicy_export_pdf, name="firepolicy_export_pdf"),
    path("fire/export/excel/", views.firepolicy_export_excel, name="firepolicy_export_excel"),
    path("fire/<int:pk>/<str:copy_type>/pdf/", views.firepolicy_pdf, name="firepolicy_pdf"),

    # ================= ENDORSEMENT =================

    path('fire/endorsements/', views.fire_endorsement_list_all, name='fire_endorsement_list_all'),
    path("fire/<int:firepolicy_pk>/endorsement/", FireEndorsementListView.as_view(), name="fire_endorsement_list"),
    path("fire/<int:firepolicy_pk>/endorsement/add/", FireEndorsementCreateView.as_view(), name="fire_endorsement_create"),
    path("endorsement/<int:pk>/", FireEndorsementDetailView.as_view(), name="fire_endorsement_detail"),
    path("endorsement/<int:pk>/edit/", FireEndorsementUpdateView.as_view(), name="fire_endorsement_edit"),
    path("endorsement/<int:pk>/delete/", FireEndorsementDeleteView.as_view(), name="fire_endorsement_delete"),
    path("fireendorsement/<int:pk>/<str:copy_type>/pdf/", views.fire_endorsement_pdf, name="fire_endorsement_pdf"),

    # ================= MARINE COVER NOTE =================
    path("marinecovernote/", MarineCoverNoteListView.as_view(), name="marinecovernote_list"),
    path("marinecovernote/add/", MarineCoverNoteCreateView.as_view(), name="marinecovernote_create"),
    path("marinecovernote/<int:pk>/", MarineCoverNoteDetailView.as_view(), name="marinecovernote_detail"),

    path('marinecovernote/<int:pk>/update/',views.MarineCoverNoteUpdateView.as_view(),name='marinecovernote_update'),
    path("marinecovernote/<int:pk>/delete/", MarineCoverNoteDeleteView.as_view(), name="marinecovernote_delete"),
    path("marinecovernote/<int:pk>/pdf/", views.marinecovernote_pdf, name="marinecovernote_pdf"),


    # ================= MARINE HULL =================

    # Marine Hull Policy
    path("marinehull/", views.MarineHullPolicyListView.as_view(), name="marine_hull_policy_list"),
    path("marinehull/add/", views.MarineHullPolicyCreateView.as_view(), name="marine_hull_policy_create"),
    path("marinehull/<int:pk>/", views.MarineHullPolicyDetailView.as_view(), name="marine_hull_policy_detail"),
    path('marine/<int:pk>/update/',MarineHullPolicyUpdateView.as_view(),name='marine_hull_policy_update'),
    path("marinehull/<int:pk>/edit/", views.MarineHullPolicyUpdateView.as_view(), name="marine_hull_policy_edit"),
    path("marinehull/<int:pk>/delete/", views.MarineHullPolicyDeleteView.as_view(), name="marine_hull_policy_delete"),
    path("marinehull/<int:pk>/pdf/", views.marine_hull_policy_pdf, name="marine_hull_policy_pdf"),

]