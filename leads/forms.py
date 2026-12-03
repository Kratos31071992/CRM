from django import forms

from crm.forms import BootstrapFormMixin
from leads.models import Lead


class LeadForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Lead
        fields = (
            "last_name",
            "first_name",
            "middle_name",
            "phone",
            "email",
            "advertisement",
        )
