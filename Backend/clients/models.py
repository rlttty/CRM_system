from django.db import models
from contracts.models import Contract  # Импорт модели Контракта из приложения contracts


class Lead(models.Model):
    """Модель Потенциального клиента (Лида)"""
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('in_work', 'В работе'),
        ('converted', 'Сделка заключена'),
        ('rejected', 'Отказ'),
    ]

    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    email = models.EmailField(verbose_name="Email", blank=True, null=True)
    phone = models.CharField(max_length=20, verbose_name="Телефон", blank=True, null=True)

    # Указываем связанную модель строкой 'marketing.Campaign'
    campaign = models.ForeignKey(
        'marketing.Campaign',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='leads',
        verbose_name="Рекламная кампания"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        verbose_name="Статус"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Лид"
        verbose_name_plural = "Лиды"

    def __str__(self):
        return f"{self.last_name} {self.first_name}"


class Client(models.Model):
    """Модель Активного клиента"""
    lead = models.OneToOneField(
        'Lead',
        on_delete=models.CASCADE,
        related_name='client_profile',
        verbose_name="Потенциальный клиент"
    )
    contract = models.ForeignKey(
        Contract,
        on_delete=models.CASCADE,
        related_name='clients',
        verbose_name="Контракт"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата перевода в активные")

    class Meta:
        verbose_name = "Активный клиент"
        verbose_name_plural = "Активные клиенты"

    def __str__(self):
        return f"Активный клиент: {self.lead.first_name} {self.lead.last_name}"
