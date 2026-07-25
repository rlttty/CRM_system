from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import F
from django.urls import reverse_lazy
from django.db.models import Count, Sum, Q
from .models import Service, Campaign
from clients.models import Lead, Client
from .forms import ServiceForm, CampaignForm


class ServiceListView(LoginRequiredMixin, ListView):
    model = Service
    template_name = 'products/products-list.html'
    context_object_name = 'products'  # Переменная, которую ждет цикл {% for product in products %}

    def get_queryset(self):
        # Переименовываем 'title' в 'name' для совместимости с версткой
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


class CampaignStatisticView(TemplateView):
    template_name = 'users/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Передаем счетчики, которые ожидает шаблон:
        context['products_count'] = Service.objects.count()
        context['advertisements_count'] = Campaign.objects.count()
        context['leads_count'] = Lead.objects.count()
        context['customers_count'] = Client.objects.count()
        return context
