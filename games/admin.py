from django.contrib import admin
from .models import Game, Category, Tag


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon', 'order']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order', 'name']


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'play_count', 'rating', 'is_featured', 'is_trending', 'is_new', 'is_active']
    list_filter = ['category', 'is_featured', 'is_trending', 'is_new', 'is_active', 'difficulty']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']
    list_editable = ['is_featured', 'is_trending', 'is_new', 'is_active']
    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'slug', 'category', 'tags', 'developer', 'difficulty')
        }),
        ('Content', {
            'fields': ('description', 'short_description', 'instructions', 'controls')
        }),
        ('Media', {
            'fields': ('thumbnail', 'thumbnail_color', 'game_url', 'is_external')
        }),
        ('Stats', {
            'fields': ('play_count', 'rating', 'rating_count')
        }),
        ('Flags', {
            'fields': ('is_featured', 'is_new', 'is_trending', 'is_active')
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords'),
            'classes': ('collapse',)
        }),
    )
