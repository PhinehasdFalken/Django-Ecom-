from django.contrib import admin
from .models import Category, Collection, Product

class ProductAdminConfig(admin.ModelAdmin):
    list_display = ('name', 'price_with_currency', 'stock', 'category', 'collection', 'created', 'updated', 'added_by', 'is_active')
    ordering =('-created',)
    search_fields = ('name', 'description')
    list_filter = ('name', 'category', 'collection')
    prepopulated_fields = {'slug': ('name',)}

    fieldsets = (
        (None, {'fields': ('name', 'price', 'stock', 'slug', 'image', 'added_by', 'is_active',)}),
        ('Categorize', {'fields': ('category', 'collection',)}),
        ('About', {'fields': ('description',)}),
    )


class CategoryAdminConfig(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


class CollectionAdminConfig(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


admin.site.register(Product, ProductAdminConfig)
admin.site.register(Category, CategoryAdminConfig)
admin.site.register(Collection, CollectionAdminConfig)
