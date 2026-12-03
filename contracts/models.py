from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models


class Contract(models.Model):
    name = models.CharField("Название", max_length=255, unique=True)
    product = models.ForeignKey(
        "products.Product",
        on_delete=models.PROTECT,
        related_name="contracts",
        verbose_name="Предоставляемая услуга",
    )
    document = models.FileField("Документ", upload_to="contracts/%Y/%m/%d")
    signing_date = models.DateField("Дата заключения")
    start_date = models.DateField("Начало действия")
    end_date = models.DateField("Окончание действия")
    cost = models.DecimalField(
        "Сумма",
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )

    class Meta:
        verbose_name = "Контракт"
        verbose_name_plural = "Контракты"
        ordering = ("-signing_date", "name")

    def clean(self):
        if self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValidationError(
                {"end_date": "Дата окончания не может быть раньше даты начала."}
            )

    def __str__(self):
        return str(self.name)
