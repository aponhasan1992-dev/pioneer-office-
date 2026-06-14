from django.urls import path
from. import views



urlpatterns = [
    path('products/', views.products_list, name='products_list'),

    path('products/<int:product_id>/product/',
         views.create_quotation,
         name='create_quotation'),

    path('product/<int:pk>/',
         views.quotation_detail,
         name='quotation_detail'),

    path('product/<int:quotation_id>/policy/',
         views.create_policy,
         name='create_policy'),
]