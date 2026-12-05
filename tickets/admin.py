from django.contrib import admin

from .models import Attraction, Order, OrderItem


@admin.register(Attraction)
class AttractionAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "active", "position")
    list_editable = ("price", "active", "position")
    prepopulated_fields = {"slug": ("name",)}


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "email", "visit_date", "total", "created_at")
    inlines = [OrderItemInline]
