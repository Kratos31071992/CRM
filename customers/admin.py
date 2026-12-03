from django.contrib import admin

from customers.models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("lead", "contract")
    search_fields = (
        "lead__last_name",
        "lead__first_name",
        "lead__middle_name",
        "contract__name",
    )
    autocomplete_fields = ("lead", "contract")
