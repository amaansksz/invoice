from django.contrib import admin

from .models import CompanyProfile, Invoice, InvoiceItem, StoneType


class InvoiceItemInline(admin.TabularInline):
    model = InvoiceItem
    extra = 0


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'created_at', 'client_name', 'subtotal')
    inlines = [InvoiceItemInline]


admin.site.register(CompanyProfile)
admin.site.register(StoneType)
