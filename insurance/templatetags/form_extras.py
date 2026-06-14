from django import template

register = template.Library()


@register.filter
def get_field(form, field_name):
    """Safely get a form field by name"""
    try:
        return form[field_name]
    except KeyError:
        return ""   # safer for template rendering


@register.filter
def attr(obj, attr_name):
    """Safely get attribute from object"""
    return getattr(obj, attr_name, "")



@register.filter
def get_field(form, field_name):
    return form[field_name]