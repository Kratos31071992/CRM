from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from crm.mixins import ProtectedDeleteMixin, RequiredPermissionMixin
from products.forms import ProductForm
from products.models import Product


class ProductListView(RequiredPermissionMixin, ListView):
    model = Product
    permission_required = "products.view_product"
    template_name = "products/products-list.html"
    context_object_name = "products"


class ProductDetailView(RequiredPermissionMixin, DetailView):
    model = Product
    permission_required = "products.view_product"
    template_name = "products/products-detail.html"


class ProductCreateView(RequiredPermissionMixin, CreateView):
    model = Product
    form_class = ProductForm
    permission_required = "products.add_product"
    template_name = "products/products-create.html"
    success_url = reverse_lazy("products:list")


class ProductUpdateView(RequiredPermissionMixin, UpdateView):
    model = Product
    form_class = ProductForm
    permission_required = "products.change_product"
    template_name = "products/products-edit.html"
    success_url = reverse_lazy("products:list")


class ProductDeleteView(ProtectedDeleteMixin, RequiredPermissionMixin, DeleteView):
    model = Product
    permission_required = "products.delete_product"
    template_name = "products/products-delete.html"
    success_url = reverse_lazy("products:list")
