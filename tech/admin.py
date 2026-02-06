from django.contrib import admin
from .models import Category, Model

# Register your models here.



@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Model)
class ModelAdmin(admin.ModelAdmin):
    list_display = ("name", "brand", "category", "price", "color")
    list_filter = ("category", "brand", "color")
    search_fields = ("name", "brand")
    ordering = ("price",)
