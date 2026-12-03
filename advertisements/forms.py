from django import forms

from advertisements.models import Advertisement
from crm.forms import BootstrapFormMixin


class AdvertisementForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Advertisement
        fields = ("name", "product", "channel", "budget")
