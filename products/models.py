from django.core.validators import MinValueValidator
from django.db import models


class Product(models.Model):
    name = models.CharField("Название", max_length=255, unique=True)
    description = models.TextField("Описание")
    cost = models.DecimalField(
        "Стоимость",
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )

    class Meta:
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"
        ordering = ("name",)

    def __str__(self):
        return str(self.name)
