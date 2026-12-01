from django import template

register = template.Library()


@register.filter(name='format_data')
def format_data(value):
    """Форматує значення для показу на сторінці."""
    if value is None or value == '':
        return 'Не вказано'
    if isinstance(value, int):
        return f'{value:,}'.replace(',', ' ')
    return str(value).strip().capitalize()
