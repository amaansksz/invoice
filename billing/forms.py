from django import forms
from django.forms import inlineformset_factory

from .models import CompanyProfile, Invoice, InvoiceItem, StoneType


class CompanyProfileForm(forms.ModelForm):
    class Meta:
        model = CompanyProfile
        fields = ['name', 'logo_text', 'phone', 'email', 'address']


class StoneTypeForm(forms.ModelForm):
    class Meta:
        model = StoneType
        fields = ['name', 'unit', 'price_per_unit']


class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = [
            'created_at',
            'client_name',
            'client_company',
            'client_address',
            'client_phone',
            'client_email',
            'client_gst_no',
            'notes',
        ]
        widgets = {
            'created_at': forms.DateInput(attrs={'type': 'date'}),
        }


class InvoiceItemForm(forms.ModelForm):
    class Meta:
        model = InvoiceItem
        fields = ['stone_type', 'description', 'quantity', 'unit_price']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['description'].required = False

    def clean(self):
        cleaned_data = super().clean()
        stone_type = cleaned_data.get('stone_type')
        description = cleaned_data.get('description')

        if stone_type and not cleaned_data.get('unit_price'):
            cleaned_data['unit_price'] = stone_type.price_per_unit
        if stone_type and not description:
            cleaned_data['description'] = stone_type.name
        if not stone_type and not description:
            raise forms.ValidationError('Add either a stone type or custom description.')
        return cleaned_data


InvoiceItemFormSet = inlineformset_factory(
    Invoice,
    InvoiceItem,
    form=InvoiceItemForm,
    extra=1,
    can_delete=True,
)
