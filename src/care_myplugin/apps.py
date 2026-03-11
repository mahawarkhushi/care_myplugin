from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _

PLUGIN_NAME = "care_myplugin"


class CareMyPluginConfig(AppConfig):
    name = PLUGIN_NAME
    verbose_name = _("Care my plugin")

    def ready(self):
        import care_myplugin.signals  # noqa F401
