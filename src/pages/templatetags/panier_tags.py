from django import template

register = template.Library()


@register.filter
def get_item(dictionary, key):
    return dictionary.get(str(key), 0)


@register.filter
def mul(value, arg):
    try:
        return value * int(arg)
    except (TypeError, ValueError):
        try:
            return float(value) * float(arg)
        except (TypeError, ValueError):
            return 0
