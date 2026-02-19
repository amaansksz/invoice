from decimal import Decimal

from django.db import models
from django.db.models import F, Sum
from django.db.models.functions import Coalesce
from django.utils import timezone


class CompanyProfile(models.Model):
    name = models.CharField(max_length=200, default='Sabir Constructions')
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    logo_text = models.CharField(max_length=120, blank=True, help_text='Use initials for a text logo.')

    def __str__(self):
        return self.name


class StoneType(models.Model):
    name = models.CharField(max_length=120, unique=True)
    unit = models.CharField(max_length=20, default='ton')
    price_per_unit = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f'{self.name} ({self.price_per_unit})'


class Invoice(models.Model):
    invoice_number = models.CharField(max_length=30, unique=True, editable=False)
    created_at = models.DateField(default=timezone.now)

    client_name = models.CharField(max_length=200)
    client_company = models.CharField(max_length=200, blank=True)
    client_address = models.TextField(blank=True)
    client_phone = models.CharField(max_length=50, blank=True)
    client_email = models.EmailField(blank=True)
    client_gst_no = models.CharField(max_length=100, blank=True)

    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-created_at', '-id']

    def save(self, *args, **kwargs):
        if not self.invoice_number:
            date_code = timezone.now().strftime('%Y%m%d')
            last_invoice = Invoice.objects.filter(invoice_number__startswith=f'SC-{date_code}').order_by('-id').first()
            next_number = 1 if not last_invoice else int(last_invoice.invoice_number.split('-')[-1]) + 1
            self.invoice_number = f'SC-{date_code}-{next_number:03d}'
        super().save(*args, **kwargs)

    def recalculate_totals(self):
        total = self.items.aggregate(
            total=Coalesce(Sum(F('quantity') * F('unit_price')), Decimal('0.00'))
        )['total']
        self.subtotal = total
        self.save(update_fields=['subtotal'])

    def __str__(self):
        return self.invoice_number


class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, related_name='items', on_delete=models.CASCADE)
    stone_type = models.ForeignKey(StoneType, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.CharField(max_length=220)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f'{self.description} x {self.quantity}'

    @property
    def line_total(self):
        return self.quantity * self.unit_price
