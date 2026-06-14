from django.contrib import admin
from .models import Product

class ProductAdmin(admin.ModelAdmin):
    list_display = ()
    list_filter = ()
    search_fields = ()


admin.site.register(Product)