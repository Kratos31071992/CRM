from django.contrib import admin

from leads.models import Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "middle_name", "phone", "email", "advertisement")
    list_filter = ("advertisement",)
    search_fields = ("last_name", "first_name", "middle_name", "phone", "email")
    autocomplete_fields = ("advertisement",)
