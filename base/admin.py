from django.contrib import admin
from .models import Products

# Register your models here.

class ProductAdmin (admin.ModelAdmin):
    list_display = ["name", "price"]
    list_editable = ["price"]
    search_fields = ["name"]
    

admin.site.register (Products, ProductAdmin)