from django.contrib.auth.forms import AuthenticationForm

from crm.forms import BootstrapFormMixin


class UserAuthenticationForm(BootstrapFormMixin, AuthenticationForm):
    pass
