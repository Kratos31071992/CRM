from django.contrib import admin

from contracts.models import Contract


@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ("name", "product", "signing_date", "start_date", "end_date", "cost")
    list_filter = ("product", "signing_date")
    search_fields = ("name",)
    autocomplete_fields = ("product",)
