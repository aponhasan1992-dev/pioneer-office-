from django.urls import path

from. import views

app_name = "PHR"

urlpatterns = [

path("banks/", views.bank_list, name="bank_list"),
path("banks/add/", views.bank_add, name="bank_add"),

path("bank-branches/", views.bank_branch_list, name="bank_branch_list"),
path("bank-branches/add/", views.bank_branch_add, name="bank_branch_add"),

path("fire/add/", views.firepolicy_add, name="firepolicy_add"),
path("fire/", views.firepolicy_list, name="firepolicy_list"),

path("marinecovernote/add/", views.marine_covernote_add, name="marine_covernote_add"),
path("marinecovernote/", views.marine_covernote_list, name="marine_covernote_list"),

]