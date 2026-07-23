from django.urls import path
from .views import (
    ServiceListView,
    ServiceCreateView,
    ServiceDetailView,
    ServiceUpdateView,
    ServiceDeleteView,
    CampaignListView,
    CampaignCreateView,
    CampaignDetailView,
    CampaignUpdateView,
    CampaignDeleteView,
    CampaignStatisticView
)

urlpatterns = [
    # --- Услуги (Products) ---
    path('products/', ServiceListView.as_view(), name='service_list'),
    path('products/new/', ServiceCreateView.as_view(), name='service_create'),
    path('products/<int:pk>/', ServiceDetailView.as_view(), name='service_detail'),
    path('products/<int:pk>/edit/', ServiceUpdateView.as_view(), name='service_edit'),
    path('products/<int:pk>/delete/', ServiceDeleteView.as_view(), name='service_delete'),

    # --- Рекламные кампании (Ads) ---
    path('ads/', CampaignListView.as_view(), name='campaign_list'),
    path('ads/new/', CampaignCreateView.as_view(), name='campaign_create'),
    path('ads/<int:pk>/', CampaignDetailView.as_view(), name='campaign_detail'),
    path('ads/<int:pk>/edit/', CampaignUpdateView.as_view(), name='campaign_edit'),
    path('ads/<int:pk>/delete/', CampaignDeleteView.as_view(), name='campaign_delete'),
    path('ads/statistic/', CampaignStatisticView.as_view(), name='campaign_statistic'),
]
