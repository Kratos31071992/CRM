from django.contrib.auth.models import Group, Permission
from django.db.models.signals import post_migrate

CRM_APPS = ("products", "advertisements", "leads", "contracts", "customers")
STATISTICS_PERMISSION = ("advertisements", "view_statistics")
ROLE_PERMISSIONS = {
    "Оператор": (
        ("leads", "add_lead"),
        ("leads", "change_lead"),
        ("leads", "view_lead"),
        STATISTICS_PERMISSION,
    ),
    "Маркетолог": (
        ("products", "add_product"),
        ("products", "change_product"),
        ("products", "view_product"),
        ("advertisements", "add_advertisement"),
        ("advertisements", "change_advertisement"),
        ("advertisements", "view_advertisement"),
        STATISTICS_PERMISSION,
    ),
    "Менеджер": (
        ("contracts", "add_contract"),
        ("contracts", "change_contract"),
        ("contracts", "view_contract"),
        ("leads", "view_lead"),
        ("customers", "add_customer"),
        ("customers", "change_customer"),
        ("customers", "view_customer"),
        STATISTICS_PERMISSION,
    ),
}


def create_roles(sender, **_kwargs):
    if sender.label != "customers":
        return
    administrator, _ = Group.objects.get_or_create(name="Администратор")
    administrator.permissions.set(
        Permission.objects.filter(content_type__app_label__in=(*CRM_APPS, "auth"))
    )
    for role, permissions in ROLE_PERMISSIONS.items():
        group, _ = Group.objects.get_or_create(name=role)
        permission_objects = [
            Permission.objects.get(
                content_type__app_label=app_label,
                codename=codename,
            )
            for app_label, codename in permissions
        ]
        group.permissions.set(permission_objects)


def connect_signals():
    post_migrate.connect(create_roles, dispatch_uid="users.create_roles")
