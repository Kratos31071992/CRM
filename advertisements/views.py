from decimal import Decimal

from django.db.models import (
    Count,
    DecimalField,
    ExpressionWrapper,
    F,
    Sum,
    Value,
)
from django.db.models.functions import Coalesce, NullIf
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from advertisements.forms import AdvertisementForm
from advertisements.models import Advertisement
from crm.mixins import ProtectedDeleteMixin, RequiredPermissionMixin


class AdvertisementListView(RequiredPermissionMixin, ListView):
    model = Advertisement
    permission_required = "advertisements.view_advertisement"
    template_name = "ads/ads-list.html"
    context_object_name = "ads"


class AdvertisementDetailView(RequiredPermissionMixin, DetailView):
    queryset = Advertisement.objects.select_related("product")
    permission_required = "advertisements.view_advertisement"
    template_name = "ads/ads-detail.html"


class AdvertisementCreateView(RequiredPermissionMixin, CreateView):
    model = Advertisement
    form_class = AdvertisementForm
    permission_required = "advertisements.add_advertisement"
    template_name = "ads/ads-create.html"
    success_url = reverse_lazy("advertisements:list")


class AdvertisementUpdateView(RequiredPermissionMixin, UpdateView):
    model = Advertisement
    form_class = AdvertisementForm
    permission_required = "advertisements.change_advertisement"
    template_name = "ads/ads-edit.html"
    success_url = reverse_lazy("advertisements:list")


class AdvertisementDeleteView(ProtectedDeleteMixin, RequiredPermissionMixin, DeleteView):
    model = Advertisement
    permission_required = "advertisements.delete_advertisement"
    template_name = "ads/ads-delete.html"
    success_url = reverse_lazy("advertisements:list")


class AdvertisementStatisticView(RequiredPermissionMixin, ListView):
    permission_required = "advertisements.view_statistics"
    template_name = "ads/ads-statistic.html"
    context_object_name = "ads"

    def get_queryset(self):
        zero = Value(
            Decimal("0"),
            output_field=DecimalField(max_digits=12, decimal_places=2),
        )
        income = Coalesce(Sum("leads__customer__contract__cost"), zero)
        profit = ExpressionWrapper(
            income / NullIf(F("budget"), zero),
            output_field=DecimalField(max_digits=14, decimal_places=2),
        )
        return Advertisement.objects.select_related("product").annotate(
            leads_count=Count("leads", distinct=True),
            customers_count=Count("leads__customer", distinct=True),
            contracts_total=income,
            profit=profit,
        )
