from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import F, Count, Sum, Q
from django.urls import reverse_lazy

from .models import Service, Campaign
from clients.models import Lead, Client
from contracts.models import Contract  # Добавили импорт контрактов
from .forms import ServiceForm, CampaignForm


class ServiceListView(LoginRequiredMixin, ListView):
    model = Service
    template_name = 'products/products-list.html'
    context_object_name = 'products'

    def get_queryset(self):
        return Service.objects.annotate(name=F('title'))


class ServiceCreateView(LoginRequiredMixin, CreateView):
    model = Service
    form_class = ServiceForm
    template_name = 'products/products-create.html'
    success_url = reverse_lazy('service_list')


class ServiceDetailView(LoginRequiredMixin, DetailView):
    model = Service
    template_name = 'products/products-detail.html'


class ServiceUpdateView(LoginRequiredMixin, UpdateView):
    model = Service
    fields = ['title', 'description', 'price']
    template_name = 'products/products-edit.html'

    def get_success_url(self):
        return reverse_lazy('service_detail', kwargs={'pk': self.object.pk})


class ServiceDeleteView(LoginRequiredMixin, DeleteView):
    model = Service
    template_name = 'products/products-delete.html'
    success_url = reverse_lazy('service_list')


class CampaignListView(LoginRequiredMixin, ListView):
    model = Campaign
    template_name = 'ads/ads-list.html'
    context_object_name = 'ads'


class CampaignDetailView(LoginRequiredMixin, DetailView):
    model = Campaign
    template_name = 'ads/ads-detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        campaign = self.object

        # Локальная статистика для конкретной кампании
        total_expenses = campaign.budget or 0
        contracts_sum = campaign.contracts_total_amount
        ratio = campaign.contracts_to_budget_ratio

        context['total_expenses'] = total_expenses
        context['contracts_sum'] = contracts_sum
        context['contracts_to_expenses_ratio'] = ratio
        return context


class CampaignCreateView(LoginRequiredMixin, CreateView):
    model = Campaign
    form_class = CampaignForm
    template_name = 'ads/ads-create.html'
    success_url = reverse_lazy('campaign_list')


class CampaignUpdateView(LoginRequiredMixin, UpdateView):
    model = Campaign
    form_class = CampaignForm
    template_name = 'ads/ads-edit.html'

    def get_success_url(self):
        return reverse_lazy('campaign_detail', kwargs={'pk': self.object.pk})


class CampaignDeleteView(LoginRequiredMixin, DeleteView):
    model = Campaign
    template_name = 'ads/ads-delete.html'
    success_url = reverse_lazy('campaign_list')


class CampaignStatisticView(LoginRequiredMixin, TemplateView):
    template_name = 'users/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Базовые счетчики
        context['products_count'] = Service.objects.count()
        context['advertisements_count'] = Campaign.objects.count()
        context['leads_count'] = Lead.objects.count()
        context['customers_count'] = Client.objects.count()

        # Глобальная статистика затрат и контрактов
        total_expenses = Campaign.objects.aggregate(total=Sum('budget'))['total'] or 0
        total_contracts_amount = Contract.objects.aggregate(total=Sum('amount'))['total'] or 0

        # Соотношение общих контрактов к общим затратам
        if total_expenses > 0:
            global_ratio = round(float(total_contracts_amount) / float(total_expenses), 2)
        else:
            global_ratio = 0.00

        context['total_expenses'] = total_expenses
        context['total_contracts_amount'] = total_contracts_amount
        context['global_ratio'] = global_ratio

        return context
