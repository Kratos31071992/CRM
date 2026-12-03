from django.db import models


class Customer(models.Model):
    lead = models.OneToOneField(
        "leads.Lead",
        on_delete=models.PROTECT,
        related_name="customer",
        verbose_name="Потенциальный клиент",
    )
    contract = models.OneToOneField(
        "contracts.Contract",
        on_delete=models.PROTECT,
        related_name="customer",
        verbose_name="Контракт",
    )

    class Meta:
        verbose_name = "Активный клиент"
        verbose_name_plural = "Активные клиенты"
        ordering = ("lead__last_name", "lead__first_name")

    def __str__(self):
        return str(self.lead)
