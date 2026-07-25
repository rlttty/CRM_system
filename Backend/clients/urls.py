from django.urls import path
from .views import (
    LeadListView,
    LeadDetailView,
    LeadCreateView,
    LeadUpdateView,
    LeadDeleteView,
    ClientListView,
    ConvertLeadToClientView,
    ClientDetailView,
    ClientUpdateView,
    ClientDeleteView,
    ClientCreateView
)

urlpatterns = [
    path('leads/', LeadListView.as_view(), name='lead_list'),
    path('leads/new/', LeadCreateView.as_view(), name='lead_create'),
    path('leads/<int:pk>/', LeadDetailView.as_view(), name='lead_detail'),
    path('leads/<int:pk>/edit/', LeadUpdateView.as_view(), name='lead_edit'),
    path('leads/<int:pk>/delete/', LeadDeleteView.as_view(), name='lead_delete'),
    path('customers/', ClientListView.as_view(), name='client_list'),
    path('customers/new/', ClientCreateView.as_view(), name='customer_create'),
    path('customers/<int:pk>/', ClientDetailView.as_view(), name='client_detail'),
    path('customers/<int:pk>/edit/', ClientUpdateView.as_view(), name='client_edit'),
    path('customers/<int:pk>/delete/', ClientDeleteView.as_view(), name='client_delete'),

    # Перевод лида в активного клиента
    path('leads/<int:lead_id>/convert/', ConvertLeadToClientView.as_view(), name='convert_lead'),
]
