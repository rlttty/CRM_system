from django.shortcuts import get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

from .models import Lead, Client
from .forms import LeadForm, ClientCreateForm


# --- ПРИВЛЕЧЕНИЕ / ЛИДЫ ---

class LeadListView(LoginRequiredMixin, ListView):
    model = Lead
    template_name = 'leads/leads-list.html'
    context_object_name = 'leads'


class LeadDetailView(LoginRequiredMixin, DetailView):
    model = Lead
    template_name = 'leads/leads-detail.html'


class LeadCreateView(LoginRequiredMixin, CreateView):
    model = Lead
    form_class = LeadForm
    template_name = 'leads/leads-create.html'
    success_url = reverse_lazy('lead_list')


class LeadUpdateView(LoginRequiredMixin, UpdateView):
    model = Lead
    form_class = LeadForm
    template_name = 'leads/leads-edit.html'

    def get_success_url(self):
        return reverse_lazy('lead_detail', kwargs={'pk': self.object.pk})


class LeadDeleteView(LoginRequiredMixin, DeleteView):
    model = Lead
    template_name = 'leads/leads-delete.html'
    success_url = reverse_lazy('lead_list')


# --- АКТИВНЫЕ КЛИЕНТЫ (CRUD) ---

class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    template_name = 'customers/customers-list.html'
    context_object_name = 'customers'


class ClientDetailView(LoginRequiredMixin, DetailView):
    model = Client
    template_name = 'customers/customers-detail.html'


class ClientCreateView(LoginRequiredMixin, CreateView):
    """Обычное создание активного клиента"""
    model = Client
    form_class = ClientCreateForm
    template_name = 'customers/customers-create.html'
    success_url = reverse_lazy('client_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        # Меняем статус выбранного лида на "converted"
        lead = form.cleaned_data['lead']
        lead.status = 'converted'
        lead.save()
        return response


class ConvertLeadToClientView(LoginRequiredMixin, CreateView):
    """Создание активного клиента (только из потенциального/лида)"""
    model = Client
    form_class = ClientCreateForm
    template_name = 'customers/customers-create.html'
    success_url = reverse_lazy('client_list')

    def get_initial(self):
        initial = super().get_initial()
        lead = get_object_or_404(Lead, pk=self.kwargs['lead_id'])
        initial['lead'] = lead
        return initial

    def form_valid(self, form):
        response = super().form_valid(form)
        # Меняем статус лида при успешной конвертации
        lead = form.cleaned_data['lead']
        lead.status = 'converted'
        lead.save()
        return response


class ClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    form_class = ClientCreateForm
    template_name = 'customers/customers-edit.html'

    def get_success_url(self):
        return reverse_lazy('client_detail', kwargs={'pk': self.object.pk})


class ClientDeleteView(LoginRequiredMixin, DeleteView):
    model = Client
    template_name = 'customers/customers-delete.html'
    success_url = reverse_lazy('client_list')
