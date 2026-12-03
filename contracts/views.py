from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from contracts.forms import ContractForm
from contracts.models import Contract
from crm.mixins import ProtectedDeleteMixin, RequiredPermissionMixin


class ContractListView(RequiredPermissionMixin, ListView):
    model = Contract
    permission_required = "contracts.view_contract"
    template_name = "contracts/contracts-list.html"
    context_object_name = "contracts"


class ContractDetailView(RequiredPermissionMixin, DetailView):
    queryset = Contract.objects.select_related("product")
    permission_required = "contracts.view_contract"
    template_name = "contracts/contracts-detail.html"


class ContractCreateView(RequiredPermissionMixin, CreateView):
    model = Contract
    form_class = ContractForm
    permission_required = "contracts.add_contract"
    template_name = "contracts/contracts-create.html"
    success_url = reverse_lazy("contracts:list")


class ContractUpdateView(RequiredPermissionMixin, UpdateView):
    model = Contract
    form_class = ContractForm
    permission_required = "contracts.change_contract"
    template_name = "contracts/contracts-edit.html"
    success_url = reverse_lazy("contracts:list")


class ContractDeleteView(ProtectedDeleteMixin, RequiredPermissionMixin, DeleteView):
    model = Contract
    permission_required = "contracts.delete_contract"
    template_name = "contracts/contracts-delete.html"
    success_url = reverse_lazy("contracts:list")
