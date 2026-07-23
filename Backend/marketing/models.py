from django.db import models


class Service(models.Model):
    """Модель предоставляемой услуги"""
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
    """Модель рекламной кампании"""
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
    def customers_count(self):
        """
        Возвращает количество активных клиентов, привлеченных этой кампанией.
        Если связь с клиентами/контрактами будет добавлена позже через related_name,
        здесь можно будет написать: self.customers.count()
        """
        if hasattr(self, 'customers'):
            return self.customers.count()
        return 0

    @property
    def profit(self):
        """
        Вычисляет соотношение лидов/контрактов к затраченному бюджету (Cost Per Lead).
        """
        if self.budget and self.budget > 0 and self.leads_count > 0:
            cpl = self.budget / self.leads_count
            return f"{cpl:.2f} тг/лид"
        return None

    class Meta:
        verbose_name = "Рекламная кампания"
        verbose_name_plural = "Рекламные кампании"
