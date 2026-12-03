from django import forms

from crm.forms import BootstrapFormMixin
from products.models import Product


class ProductForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Product
        fields = ("name", "description", "cost")
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}
