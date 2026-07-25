from django.db import models
from marketing.models import Service

class Contract(models.Model):
    """Модель Контракта"""
    title = models.CharField(max_length=255, verbose_name="Название контракта")
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='contracts',
        verbose_name="Предоставляемая услуга"
    )
    document = models.FileField(upload_to='contracts/', blank=True, null=True, verbose_name="Файл документа")
    created_at = models.DateField(verbose_name="Дата заключения")
    valid_until = models.DateField(verbose_name="Период действия (до)")
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Сумма контракта")

    class Meta:
        verbose_name = "Контракт"
        verbose_name_plural = "Контракты"

    def __str__(self):
        return f"{self.title} ({self.amount} тг.)"
