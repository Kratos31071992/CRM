from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from crm.mixins import ProtectedDeleteMixin, RequiredPermissionMixin
from leads.forms import LeadForm
from leads.models import Lead


class LeadListView(RequiredPermissionMixin, ListView):
    queryset = Lead.objects.select_related("advertisement", "customer")
    permission_required = "leads.view_lead"
    template_name = "leads/leads-list.html"
    context_object_name = "leads"


class LeadDetailView(RequiredPermissionMixin, DetailView):
    queryset = Lead.objects.select_related("advertisement")
    permission_required = "leads.view_lead"
    template_name = "leads/leads-detail.html"


class LeadCreateView(RequiredPermissionMixin, CreateView):
    model = Lead
    form_class = LeadForm
    permission_required = "leads.add_lead"
    template_name = "leads/leads-create.html"
    success_url = reverse_lazy("leads:list")


class LeadUpdateView(RequiredPermissionMixin, UpdateView):
    model = Lead
    form_class = LeadForm
    permission_required = "leads.change_lead"
    template_name = "leads/leads-edit.html"
    success_url = reverse_lazy("leads:list")


class LeadDeleteView(ProtectedDeleteMixin, RequiredPermissionMixin, DeleteView):
    model = Lead
    permission_required = "leads.delete_lead"
    template_name = "leads/leads-delete.html"
    success_url = reverse_lazy("leads:list")
