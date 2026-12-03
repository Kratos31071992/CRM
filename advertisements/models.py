from django.core.validators import MinValueValidator
from django.db import models


class Advertisement(models.Model):
    name = models.CharField("Название", max_length=255, unique=True)
    product = models.ForeignKey(
        "products.Product",
        on_delete=models.PROTECT,
        related_name="advertisements",
        verbose_name="Рекламируемая услуга",
    )
    channel = models.CharField("Канал продвижения", max_length=255)
    budget = models.DecimalField(
        "Бюджет",
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )

    class Meta:
        verbose_name = "Рекламная кампания"
        verbose_name_plural = "Рекламные кампании"
        ordering = ("name",)
        permissions = [
            (
                "view_statistics",
                "Может просматривать статистику рекламных кампаний",
            ),
        ]

    def __str__(self):
        return str(self.name)
