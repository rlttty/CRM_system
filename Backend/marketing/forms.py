from django import forms
from .models import Service, Campaign

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['title', 'price', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название услуги'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Стоимость в тенге'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Описание услуги...'}),
        }


class CampaignForm(forms.ModelForm):
    class Meta:
        model = Campaign
        fields = ['name', 'service', 'budget', 'clicks', 'leads_count', 'start_date', 'end_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'service': forms.Select(attrs={'class': 'form-select'}),
            'budget': forms.NumberInput(attrs={'class': 'form-control'}),
            'clicks': forms.NumberInput(attrs={'class': 'form-control'}),
            'leads_count': forms.NumberInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
