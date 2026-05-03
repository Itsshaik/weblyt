from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('games/', views.all_games, name='all_games'),
    path('search/', views.search_view, name='search'),
    path('category/<slug:slug>/', views.category_view, name='category'),
    path('game/<slug:slug>/', views.game_detail, name='game_detail'),
    path('play/<slug:slug>/', views.play_game, name='play_game'),
    path('submit/', views.submit_game, name='submit_game'),
    path('submit/success/<slug:slug>/', views.upload_success, name='upload_success'),
    path('api/rate/<slug:slug>/', views.rate_game, name='rate_game'),
]
