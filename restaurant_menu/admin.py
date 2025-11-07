from django.contrib import admin
from .models import Item

class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("meal", "meal_type", "status")  # 👈 Added meal_type
    list_filter = ("status", )           # 👈 Optional: filter by category too
    search_fields = ("meal", "description")

admin.site.register(Item, MenuItemAdmin)
 
 