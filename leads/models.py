from django.db import models


class Lead(models.Model):
    first_name = models.CharField("Имя", max_length=100)
    last_name = models.CharField("Фамилия", max_length=100)
    middle_name = models.CharField("Отчество", max_length=100, blank=True)
    phone = models.CharField("Телефон", max_length=30)
    email = models.EmailField("Email")
    advertisement = models.ForeignKey(
        "advertisements.Advertisement",
        on_delete=models.PROTECT,
        related_name="leads",
        verbose_name="Рекламная кампания",
    )

    class Meta:
        verbose_name = "Потенциальный клиент"
        verbose_name_plural = "Потенциальные клиенты"
        ordering = ("last_name", "first_name", "middle_name")

    @property
    def full_name(self):
        return " ".join(
            part
            for part in (self.last_name, self.first_name, self.middle_name)
            if part
        )

    def __str__(self):
        return self.full_name
