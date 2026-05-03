from django.contrib import admin
from django.urls import path, include
from django.contrib.sitemaps.views import sitemap
from games.sitemaps import GameSitemap, CategorySitemap, StaticSitemap
from games.views import robots_txt
from django.conf import settings
from django.conf.urls.static import static

sitemaps = {
    'games': GameSitemap,
    'categories': CategorySitemap,
    'static': StaticSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', robots_txt, name='robots_txt'),
    path('', include('games.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
