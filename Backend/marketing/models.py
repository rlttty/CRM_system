from django.db import models
from django.db.models import Sum


class Service(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название услуги")
    description = models.TextField(verbose_name="Описание услуги", blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Стоимость")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"


class Campaign(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название кампании")
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='campaigns',
        verbose_name="Продвигаемая услуга"
    )
    budget = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Бюджет кампании")
    clicks = models.PositiveIntegerField(default=0, verbose_name="Количество кликов")
    leads_count = models.PositiveIntegerField(default=0, verbose_name="Количество полученных лидов")
    start_date = models.DateField(verbose_name="Дата начала")
    end_date = models.DateField(verbose_name="Дата окончания", blank=True, null=True)

    def __str__(self):
        return self.name

    @property
    def contracts_total_amount(self):
        """Сумма всех заключенных контрактов по этой кампании."""
        from contracts.models import Contract

        # Связь в модели Contract идет через поле clients (во множественном числе)
        total = Contract.objects.filter(
            clients__lead__campaign=self
        ).aggregate(total=Sum('amount'))['total']

        return total or 0.00

    @property
    def contracts_to_budget_ratio(self):
        """Соотношение контрактов к затратам (бюджету)."""
        if self.budget and self.budget > 0:
            return round(float(self.contracts_total_amount) / float(self.budget), 2)
        return 0.00

    class Meta:
        verbose_name = "Рекламная кампания"
        verbose_name_plural = "Рекламные кампании"
