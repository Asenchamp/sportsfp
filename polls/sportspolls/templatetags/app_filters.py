from django import template

register = template.Library()

@register.filter
def getitem(obj, key):
    return obj.get(key)