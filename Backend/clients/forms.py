from django import forms
from .models import Lead, Client
from contracts.models import Contract


class LeadForm(forms.ModelForm):
    """Форма создания и редактирования Потенциального клиента (Лида)"""
    class Meta:
        model = Lead
        fields = ['first_name', 'last_name', 'email', 'phone', 'campaign', 'status']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'campaign': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class ClientCreateForm(forms.ModelForm):
    """Форма перевода Потенциального клиента в Активного клиента"""
    class Meta:
        model = Client
        fields = ['lead', 'contract']
        widgets = {
            'lead': forms.Select(attrs={'class': 'form-select'}),
            'contract': forms.Select(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Блокируем изменение лида в интерфейсе, как требует ТЗ[cite: 2]
        self.fields['lead'].widget.attrs['style'] = 'pointer-events: none; background-color: #e9ecef;'
