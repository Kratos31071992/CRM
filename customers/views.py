from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from crm.mixins import RequiredPermissionMixin
from customers.forms import CustomerForm
from customers.models import Customer
from leads.models import Lead


class CustomerListView(RequiredPermissionMixin, ListView):
    queryset = Customer.objects.select_related("lead", "contract")
    permission_required = "customers.view_customer"
    template_name = "customers/customers-list.html"
    context_object_name = "customers"


class CustomerDetailView(RequiredPermissionMixin, DetailView):
    queryset = Customer.objects.select_related("lead", "contract", "contract__product")
    permission_required = "customers.view_customer"
    template_name = "customers/customers-detail.html"


class CustomerCreateView(RequiredPermissionMixin, CreateView):
    lead = None
    model = Customer
    form_class = CustomerForm
    permission_required = "customers.add_customer"
    template_name = "customers/customers-create.html"

    def dispatch(self, request, *args, **kwargs):
        self.lead = get_object_or_404(Lead, pk=kwargs["lead_pk"])
        customer = Customer.objects.filter(lead=self.lead).first()
        if customer is not None:
            messages.info(request, "Этот потенциальный клиент уже стал активным.")
            return redirect("customers:detail", pk=customer.pk)
        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["lead"] = self.lead
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["lead"] = self.lead
        return context

    def get_success_url(self):
        return reverse_lazy("customers:detail", kwargs={"pk": self.object.pk})


class CustomerUpdateView(RequiredPermissionMixin, UpdateView):
    model = Customer
    form_class = CustomerForm
    permission_required = "customers.change_customer"
    template_name = "customers/customers-edit.html"
    success_url = reverse_lazy("customers:list")


class CustomerDeleteView(RequiredPermissionMixin, DeleteView):
    model = Customer
    permission_required = "customers.delete_customer"
    template_name = "customers/customers-delete.html"
    success_url = reverse_lazy("customers:list")
