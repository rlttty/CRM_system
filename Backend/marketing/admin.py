from django.contrib import admin
from .models import Service, Campaign

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'created_at')
    search_fields = ('title',)

@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('name', 'service', 'budget', 'clicks', 'leads_count', 'start_date')
    list_filter = ('service', 'start_date')
    search_fields = ('name',)
