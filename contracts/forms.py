from django import forms

from contracts.models import Contract
from crm.forms import BootstrapFormMixin


class ContractForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Contract
        fields = (
            "name",
            "product",
            "document",
            "signing_date",
            "start_date",
            "end_date",
            "cost",
        )
        widgets = {
            "signing_date": forms.DateInput(attrs={"type": "date"}),
            "start_date": forms.DateInput(attrs={"type": "date"}),
            "end_date": forms.DateInput(attrs={"type": "date"}),
        }
