import os
import zipfile
import shutil
import json

from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, Http404
from django.db.models import Q
from django.core.paginator import Paginator
from django.utils.text import slugify
from django.conf import settings

from .models import Game, Category, Tag

ALLOWED_EXTENSIONS = {'.html', '.htm', '.zip'}
MAX_UPLOAD_MB = 50


def home(request):
    featured = Game.objects.filter(is_featured=True, is_active=True)[:6]
    trending = Game.objects.filter(is_trending=True, is_active=True).order_by('-play_count')[:12]
    new_games = Game.objects.filter(is_new=True, is_active=True).order_by('-created_at')[:12]
    popular = Game.objects.filter(is_active=True).order_by('-play_count')[:12]
    categories = Category.objects.all()
    total_games = Game.objects.filter(is_active=True).count()

    context = {
        'featured': featured,
        'trending': trending,
        'new_games': new_games,
        'popular': popular,
        'categories': categories,
        'total_games': total_games,
        'page_title': 'GameHub — Play & Share Free HTML5 Games Online',
        'meta_description': 'Play hundreds of free HTML5 games instantly in your browser. Upload and share your own games too! Action, puzzle, racing, sports and more on GameHub!',
    }
    return render(request, 'games/home.html', context)


def game_detail(request, slug):
    game = get_object_or_404(Game, slug=slug, is_active=True)
    game.increment_plays()

    suggested = Game.objects.filter(
        category=game.category, is_active=True
    ).exclude(pk=game.pk).order_by('-play_count')[:8]

    if suggested.count() < 4:
        more = Game.objects.filter(is_active=True).exclude(pk=game.pk).order_by('-play_count')[:8]
        suggested = list(suggested) + [g for g in more if g not in suggested]
        suggested = suggested[:8]

    context = {
        'game': game,
        'suggested': suggested,
        'page_title': game.meta_title or f'Play {game.title} — Free Online Game | GameHub',
        'meta_description': game.meta_description,
        'meta_keywords': game.meta_keywords,
        'og_image': game.thumbnail,
    }
    return render(request, 'games/game_detail.html', context)


def play_game(request, slug):
    game = get_object_or_404(Game, slug=slug, is_active=True)
    return render(request, 'games/play.html', {'game': game})


def category_view(request, slug):
    category = get_object_or_404(Category, slug=slug)
    games_list = Game.objects.filter(category=category, is_active=True).order_by('-play_count')
    paginator = Paginator(games_list, 24)
    page = request.GET.get('page')
    games = paginator.get_page(page)

    context = {
        'category': category,
        'games': games,
        'page_title': f'{category.name} Games — Free Online {category.name} Games | GameHub',
        'meta_description': f'Play free {category.name.lower()} games online at GameHub. Browser-based, no download needed.',
    }
    return render(request, 'games/category.html', context)


def search_view(request):
    query = request.GET.get('q', '').strip()
    games = []
    if query:
        games = Game.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(tags__name__icontains=query),
            is_active=True
        ).distinct().order_by('-play_count')

    context = {
        'query': query,
        'games': games,
        'page_title': f'Search "{query}" — GameHub' if query else 'Search Games — GameHub',
        'meta_description': f'Search results for {query} on GameHub.' if query else 'Search free online games on GameHub.',
    }
    return render(request, 'games/search.html', context)


def all_games(request):
    sort = request.GET.get('sort', 'popular')
    category_slug = request.GET.get('category', '')

    games_qs = Game.objects.filter(is_active=True)
    if category_slug:
        games_qs = games_qs.filter(category__slug=category_slug)

    if sort == 'new':
        games_qs = games_qs.order_by('-created_at')
    elif sort == 'rating':
        games_qs = games_qs.order_by('-rating')
    else:
        games_qs = games_qs.order_by('-play_count')

    paginator = Paginator(games_qs, 30)
    page = request.GET.get('page')
    games = paginator.get_page(page)
    categories = Category.objects.all()
    selected_category = Category.objects.filter(slug=category_slug).first()

    context = {
        'games': games,
        'categories': categories,
        'selected_category': selected_category,
        'sort': sort,
        'page_title': 'All Games — Free Online Games | GameHub',
        'meta_description': 'Browse hundreds of free HTML5 games. Play instantly in your browser — no download, no install.',
    }
    return render(request, 'games/all_games.html', context)


def rate_game(request, slug):
    if request.method == 'POST':
        game = get_object_or_404(Game, slug=slug, is_active=True)
        data = json.loads(request.body)
        rating = float(data.get('rating', 0))
        if 1 <= rating <= 5:
            total = game.rating * game.rating_count + rating
            game.rating_count += 1
            game.rating = round(total / game.rating_count, 1)
            game.save(update_fields=['rating', 'rating_count'])
        return JsonResponse({'rating': game.rating, 'count': game.rating_count})
    return JsonResponse({'error': 'POST only'}, status=405)


# ─── GAME UPLOAD / SUBMIT ───────────────────────────────────────────────────

def submit_game(request):
    categories = Category.objects.all()
    errors = []

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        short_description = request.POST.get('short_description', '').strip()
        category_slug = request.POST.get('category', '').strip()
        developer = request.POST.get('developer', '').strip()
        developer_email = request.POST.get('developer_email', '').strip()
        instructions = request.POST.get('instructions', '').strip()
        controls = request.POST.get('controls', '').strip()
        difficulty = request.POST.get('difficulty', 'medium')
        thumbnail_color = request.POST.get('thumbnail_color', '#6c63ff').strip()
        game_file = request.FILES.get('game_file')
        thumbnail_file = request.FILES.get('thumbnail_file')

        # ── Validation ──
        if not title:
            errors.append('Game title is required.')
        if not description:
            errors.append('Description is required.')
        if not category_slug:
            errors.append('Please select a category.')
        if not game_file:
            errors.append('Game file is required (.html or .zip).')
        else:
            ext = os.path.splitext(game_file.name.lower())[1]
            if ext not in ALLOWED_EXTENSIONS:
                errors.append('Only .html and .zip files are accepted.')
            elif game_file.size > MAX_UPLOAD_MB * 1024 * 1024:
                errors.append(f'File too large. Maximum size is {MAX_UPLOAD_MB} MB.')

        if not errors:
            # ── Generate unique slug ──
            base_slug = slugify(title) or 'game'
            slug = base_slug
            counter = 1
            while Game.objects.filter(slug=slug).exists():
                slug = f'{base_slug}-{counter}'
                counter += 1

            category = Category.objects.filter(slug=category_slug).first()
            game_dir = os.path.join(settings.MEDIA_ROOT, 'games', slug)
            os.makedirs(game_dir, exist_ok=True)

            ext = os.path.splitext(game_file.name.lower())[1]

            try:
                if ext == '.zip':
                    tmp_zip = os.path.join(game_dir, '_upload.zip')
                    _save_uploaded_file(game_file, tmp_zip)
                    with zipfile.ZipFile(tmp_zip, 'r') as zf:
                        zf.extractall(game_dir)
                    os.remove(tmp_zip)

                    # If index.html is nested in a subfolder, move it up
                    index_path = os.path.join(game_dir, 'index.html')
                    if not os.path.exists(index_path):
                        index_path = _find_and_hoist_index(game_dir)

                    if not index_path or not os.path.exists(index_path):
                        errors.append('Your ZIP must contain an index.html file at its root.')
                        shutil.rmtree(game_dir, ignore_errors=True)

                else:  # .html / .htm
                    index_path = os.path.join(game_dir, 'index.html')
                    _save_uploaded_file(game_file, index_path)

            except zipfile.BadZipFile:
                errors.append('The uploaded ZIP file is corrupted.')
                shutil.rmtree(game_dir, ignore_errors=True)
            except Exception as e:
                errors.append(f'File processing error: {str(e)}')
                shutil.rmtree(game_dir, ignore_errors=True)

        if not errors:
            game_url = f'{settings.MEDIA_URL}games/{slug}/index.html'
            thumbnail_url = ''

            # ── Save thumbnail ──
            if thumbnail_file and thumbnail_file.size > 0:
                thumb_ext = os.path.splitext(thumbnail_file.name.lower())[1]
                if thumb_ext in {'.png', '.jpg', '.jpeg', '.gif', '.webp'}:
                    thumb_dir = os.path.join(settings.MEDIA_ROOT, 'thumbnails')
                    os.makedirs(thumb_dir, exist_ok=True)
                    thumb_path = os.path.join(thumb_dir, f'{slug}{thumb_ext}')
                    _save_uploaded_file(thumbnail_file, thumb_path)
                    thumbnail_url = f'{settings.MEDIA_URL}thumbnails/{slug}{thumb_ext}'

            game = Game.objects.create(
                title=title,
                slug=slug,
                description=description,
                short_description=short_description,
                category=category,
                developer=developer,
                developer_email=developer_email,
                instructions=instructions,
                controls=controls,
                difficulty=difficulty,
                thumbnail_color=thumbnail_color,
                thumbnail=thumbnail_url,
                game_url=game_url,
                uploaded_path=game_dir,
                upload_status='approved',
                is_active=True,
                is_new=True,
                is_trending=False,
                is_featured=False,
                play_count=0,
                rating=0.0,
                rating_count=0,
            )
            return redirect('upload_success', slug=game.slug)

    context = {
        'categories': categories,
        'errors': errors,
        'form': request.POST if request.method == 'POST' else {},
        'page_title': 'Submit Your Game — GameHub',
        'meta_description': 'Upload and share your HTML5 game on GameHub. Reach players instantly. Upload a ZIP or HTML file and go live in seconds.',
    }
    return render(request, 'games/submit.html', context)


def upload_success(request, slug):
    game = get_object_or_404(Game, slug=slug)
    context = {
        'game': game,
        'page_title': f'{game.title} Uploaded — GameHub',
    }
    return render(request, 'games/upload_success.html', context)


# ── Helpers ──────────────────────────────────────────────────────────────────

def _save_uploaded_file(f, dest_path):
    with open(dest_path, 'wb') as out:
        for chunk in f.chunks():
            out.write(chunk)


def _find_and_hoist_index(game_dir):
    """If index.html is inside a single subdirectory, move everything up."""
    for root, dirs, files in os.walk(game_dir):
        if root == game_dir:
            continue
        if 'index.html' in files:
            for item in os.listdir(root):
                src = os.path.join(root, item)
                dst = os.path.join(game_dir, item)
                if not os.path.exists(dst):
                    shutil.move(src, dst)
            return os.path.join(game_dir, 'index.html')
    return None


# ── Misc ─────────────────────────────────────────────────────────────────────

def robots_txt(request):
    from django.http import HttpResponse
    content = """User-agent: *
Allow: /
Disallow: /admin/
Disallow: /play/

Sitemap: /sitemap.xml
"""
    return HttpResponse(content, content_type='text/plain')
