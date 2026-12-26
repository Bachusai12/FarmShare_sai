from django import template
from django.utils.translation import get_language

from farmshare_project.translations import TRANSLATIONS

register = template.Library()


@register.simple_tag
def t(key):
    language = (get_language() or "en").split("-")[0]
    return TRANSLATIONS.get(language, TRANSLATIONS["en"]).get(
        key,
        TRANSLATIONS["en"].get(key, key),
    )
