"""Connecteurs d'import vers les outils ITSM."""
from .base import pousser  # noqa: F401
from .confluence import Confluence
from .freshservice import Freshservice
from .glpi import Glpi
from .itop import Itop
from .servicenow import ServiceNow
from .zendesk import Zendesk

CONNECTEURS = {
    "glpi": Glpi,
    "confluence": Confluence,      # Jira Service Management (base de connaissances Confluence)
    "servicenow": ServiceNow,
    "zendesk": Zendesk,
    "freshservice": Freshservice,
    "itop": Itop,
}
