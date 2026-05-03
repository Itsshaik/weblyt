from .models import Category


def site_context(request):
    categories = Category.objects.all()[:10]
    return {
        'nav_categories': categories,
        'site_name': 'GameHub',
        'site_tagline': 'Play Free Games Online',
    }
