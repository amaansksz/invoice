from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CompanyProfileForm, InvoiceForm, InvoiceItemFormSet, StoneTypeForm
from .models import CompanyProfile, Invoice, StoneType


def _company_profile():
    return CompanyProfile.objects.first()


def dashboard(request):
    invoices = Invoice.objects.all()[:20]
    return render(request, 'billing/dashboard.html', {'invoices': invoices, 'company': _company_profile()})


def settings_page(request):
    company = CompanyProfile.objects.first() or CompanyProfile()
    stone_form = StoneTypeForm()

    if request.method == 'POST' and 'save_company' in request.POST:
        company_form = CompanyProfileForm(request.POST, instance=company)
        if company_form.is_valid():
            company_form.save()
            messages.success(request, 'Company details saved.')
            return redirect('settings_page')
    else:
        company_form = CompanyProfileForm(instance=company)

    if request.method == 'POST' and 'add_stone' in request.POST:
        stone_form = StoneTypeForm(request.POST)
        if stone_form.is_valid():
            stone_form.save()
            messages.success(request, 'Stone type added.')
            return redirect('settings_page')

    stones = StoneType.objects.order_by('name')
    return render(
        request,
        'billing/settings.html',
        {'company_form': company_form, 'stone_form': stone_form, 'stones': stones, 'company': _company_profile()},
    )


def stone_edit(request, pk):
    stone = get_object_or_404(StoneType, pk=pk)
    if request.method == 'POST':
        form = StoneTypeForm(request.POST, instance=stone)
        if form.is_valid():
            form.save()
            messages.success(request, 'Stone type updated.')
            return redirect('settings_page')
    else:
        form = StoneTypeForm(instance=stone)
    return render(request, 'billing/stone_edit.html', {'form': form, 'stone': stone, 'company': _company_profile()})


def stone_delete(request, pk):
    stone = get_object_or_404(StoneType, pk=pk)
    if request.method == 'POST':
        stone.delete()
        messages.success(request, 'Stone type deleted.')
    return redirect('settings_page')


def invoice_create(request):
    invoice = Invoice()
    if request.method == 'POST':
        form = InvoiceForm(request.POST, instance=invoice)
        formset = InvoiceItemFormSet(request.POST, instance=invoice, prefix='items')
        if form.is_valid() and formset.is_valid():
            invoice = form.save()
            items = formset.save(commit=False)
            for deleted in formset.deleted_objects:
                deleted.delete()
            for item in items:
                if item.stone_type and not item.description:
                    item.description = item.stone_type.name
                if item.stone_type and (not item.unit_price or item.unit_price == 0):
                    item.unit_price = item.stone_type.price_per_unit
                item.invoice = invoice
                item.save()
            invoice.recalculate_totals()
            messages.success(request, 'Invoice created successfully.')
            return redirect('invoice_detail', pk=invoice.pk)
    else:
        form = InvoiceForm(instance=invoice)
        formset = InvoiceItemFormSet(instance=invoice, prefix='items')

    stones = StoneType.objects.order_by('name')
    return render(
        request,
        'billing/invoice_form.html',
        {'form': form, 'formset': formset, 'stones': stones, 'company': _company_profile()},
    )


def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    return render(request, 'billing/invoice_detail.html', {'invoice': invoice, 'company': _company_profile()})
