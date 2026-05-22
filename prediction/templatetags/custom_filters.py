"""
Custom template tags and filters.
"""
from django import template

register = template.Library()


@register.filter
def get_item(dictionary, key):
    """Get item from dictionary using a key."""
    if isinstance(dictionary, dict):
        return dictionary.get(key)
    return None


@register.filter
def get_dict_keys(dictionary):
    """Get keys from dictionary."""
    if isinstance(dictionary, dict):
        return dictionary.keys()
    return []


@register.filter
def cut_underscores(value):
    """Remove underscores and replace with spaces."""
    if isinstance(value, str):
        return value.replace('_', ' ').title()
    return value


@register.filter
def badge_class(status):
    """Get badge class based on status."""
    status_map = {
        'Excellent': 'success',
        'Good': 'primary',
        'Fair': 'warning',
        'Needs Improvement': 'danger'
    }
    return status_map.get(status, 'secondary')
