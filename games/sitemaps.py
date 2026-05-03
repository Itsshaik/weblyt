from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Game, Category


class GameSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return Game.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        return obj.get_absolute_url()


class CategorySitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.7

    def items(self):
        return Category.objects.all()

    def location(self, obj):
        return obj.get_absolute_url()


class StaticSitemap(Sitemap):
    changefreq = 'daily'
    priority = 1.0

    def items(self):
        return ['home', 'all_games']

    def location(self, item):
        return reverse(item)
