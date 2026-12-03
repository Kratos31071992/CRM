from django import forms

from crm.forms import BootstrapFormMixin
from customers.models import Customer


class CustomerForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Customer
        fields = ("lead", "contract")

    def __init__(self, *args, lead=None, **kwargs):
        super().__init__(*args, **kwargs)
        selected_lead = lead
        if selected_lead is None and self.instance.pk:
            selected_lead = self.instance.lead
        if selected_lead is not None:
            self.fields["lead"].initial = selected_lead
            self.fields["lead"].disabled = True
