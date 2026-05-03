from django.core.management.base import BaseCommand
from games.models import Category, Tag, Game


CATEGORIES = [
    ('Action', 'action', '⚔️', '#ff6b6b', 'Fast-paced action and adventure games', 1),
    ('Puzzle', 'puzzle', '🧩', '#6c63ff', 'Brain-teasing puzzle and logic games', 2),
    ('Racing', 'racing', '🏎️', '#ff9f43', 'Exciting racing and driving games', 3),
    ('Sports', 'sports', '⚽', '#00d68f', 'Football, basketball, and sports games', 4),
    ('Arcade', 'arcade', '🕹️', '#fd79a8', 'Classic and retro arcade games', 5),
    ('Strategy', 'strategy', '♟️', '#a29bfe', 'Strategy and tower defense games', 6),
    ('Adventure', 'adventure', '🗺️', '#55efc4', 'Exploration and adventure games', 7),
    ('Casual', 'casual', '🎈', '#fdcb6e', 'Easy-to-play casual and idle games', 8),
]

TAGS_LIST = ['multiplayer', 'singleplayer', '2d', '3d', 'retro', 'shooting', 'jumping',
             'driving', 'logic', 'math', 'kids', 'html5', 'browser', 'mobile', 'touch']

GAMES = [
    {
        'title': 'Snake Classic',
        'slug': 'snake-classic',
        'category': 'arcade',
        'description': 'The timeless Snake game reimagined in HTML5. Control your snake, eat food to grow, and avoid hitting the walls or yourself. How long can your snake get?',
        'short_description': 'Classic Snake game — grow your snake, avoid walls!',
        'game_url': '/static/games/snake/index.html',
        'thumbnail_color': '#6c63ff',
        'instructions': 'Use arrow keys or WASD to move your snake. Eat the red food to grow longer. Avoid hitting the walls or your own tail.',
        'controls': 'Arrow Keys / WASD — Move snake',
        'difficulty': 'easy',
        'play_count': 45200,
        'rating': 4.6,
        'rating_count': 890,
        'is_featured': True,
        'is_trending': True,
        'is_new': False,
        'tags': ['singleplayer', '2d', 'retro', 'html5'],
        'meta_keywords': 'snake game, classic snake, html5 snake, browser snake game',
    },
    {
        'title': '2048',
        'slug': '2048-puzzle',
        'category': 'puzzle',
        'description': 'The addictive 2048 number puzzle game. Slide tiles to combine them and reach the 2048 tile. Simple to learn, hard to master!',
        'short_description': 'Combine number tiles to reach 2048!',
        'game_url': '/static/games/2048/index.html',
        'thumbnail_color': '#ff9f43',
        'instructions': 'Swipe or use arrow keys to slide all tiles. When two tiles with the same number touch, they merge into one. Reach 2048 to win!',
        'controls': 'Arrow Keys / Swipe — Slide tiles',
        'difficulty': 'medium',
        'play_count': 82100,
        'rating': 4.8,
        'rating_count': 1540,
        'is_featured': True,
        'is_trending': True,
        'is_new': False,
        'tags': ['singleplayer', '2d', 'logic', 'math', 'html5', 'mobile'],
        'meta_keywords': '2048 game, number puzzle, tile puzzle, 2048 online',
    },
    {
        'title': 'Tic Tac Toe',
        'slug': 'tic-tac-toe',
        'category': 'puzzle',
        'description': 'Play the classic Tic Tac Toe game against a friend or smart AI. Get three in a row to win! Features single and two-player modes with three difficulty levels.',
        'short_description': 'Classic Tic Tac Toe vs AI or a friend!',
        'game_url': '/static/games/tictactoe/index.html',
        'thumbnail_color': '#00d68f',
        'instructions': 'Click any empty square to place your mark (X or O). First player to get three in a row — horizontally, vertically, or diagonally — wins!',
        'controls': 'Mouse click — Place your mark',
        'difficulty': 'easy',
        'play_count': 35400,
        'rating': 4.3,
        'rating_count': 620,
        'is_featured': False,
        'is_trending': False,
        'is_new': True,
        'tags': ['multiplayer', 'singleplayer', '2d', 'logic', 'kids'],
        'meta_keywords': 'tic tac toe, noughts and crosses, xo game, online tic tac toe',
    },
    {
        'title': 'Memory Match',
        'slug': 'memory-match',
        'category': 'puzzle',
        'description': 'Test your memory with this card matching game. Flip cards to find matching pairs. Complete all pairs in the fewest moves possible. Great brain training!',
        'short_description': 'Flip cards and find all matching pairs!',
        'game_url': '/static/games/memory/index.html',
        'thumbnail_color': '#a29bfe',
        'instructions': 'Click any card to flip it face up. Remember card positions and find matching pairs. Match all pairs to win. Try to beat your best score!',
        'controls': 'Mouse click — Flip cards',
        'difficulty': 'easy',
        'play_count': 28700,
        'rating': 4.4,
        'rating_count': 480,
        'is_featured': False,
        'is_trending': True,
        'is_new': True,
        'tags': ['singleplayer', '2d', 'logic', 'kids', 'html5', 'mobile'],
        'meta_keywords': 'memory game, card matching, memory match, concentration game',
    },
    {
        'title': 'Breakout',
        'slug': 'breakout-classic',
        'category': 'arcade',
        'description': 'The legendary Breakout arcade game! Control the paddle to bounce the ball and break all the bricks. Multiple levels, power-ups, and increasing difficulty!',
        'short_description': 'Break all the bricks with your bouncing ball!',
        'game_url': '/static/games/breakout/index.html',
        'thumbnail_color': '#fd79a8',
        'instructions': 'Move your paddle left and right to keep the ball in play. Break all the bricks to advance to the next level. Don\'t let the ball fall off the bottom!',
        'controls': 'Arrow Keys / Mouse — Move paddle',
        'difficulty': 'medium',
        'play_count': 51900,
        'rating': 4.5,
        'rating_count': 970,
        'is_featured': True,
        'is_trending': True,
        'is_new': False,
        'tags': ['singleplayer', '2d', 'retro', 'arcade', 'html5'],
        'meta_keywords': 'breakout game, brick breaker, arkanoid, breakout online',
    },
    {
        'title': 'Tetris',
        'slug': 'tetris-classic',
        'category': 'puzzle',
        'description': 'The iconic Tetris puzzle game! Stack falling tetrominoes, clear complete lines, and survive as long as possible. Speed increases as you level up!',
        'short_description': 'Stack tetrominoes and clear lines!',
        'game_url': '/static/games/tetris/index.html',
        'thumbnail_color': '#6c63ff',
        'instructions': 'Use left/right arrows to move pieces, up arrow to rotate, down arrow to drop faster. Clear lines to score points. The game ends when blocks reach the top.',
        'controls': 'Arrow Keys — Move / Rotate / Drop pieces',
        'difficulty': 'medium',
        'play_count': 93800,
        'rating': 4.9,
        'rating_count': 2100,
        'is_featured': True,
        'is_trending': True,
        'is_new': False,
        'tags': ['singleplayer', '2d', 'retro', 'logic', 'html5'],
        'meta_keywords': 'tetris game, tetris online, block game, tetromino puzzle',
    },
    {
        'title': 'Chess Master',
        'slug': 'chess-master',
        'category': 'strategy',
        'description': 'Premium chess game with a powerful AI opponent and two-player mode. Features full chess rules including castling, en passant, and pawn promotion. Play against an AI bot at four difficulty levels — from Beginner to Expert — or face a friend in local two-player mode. Includes a move history panel, material advantage tracker, position evaluation bar, and game timers.',
        'short_description': 'Premium chess — play vs AI bot or a friend!',
        'game_url': '/static/games/chess/index.html',
        'thumbnail_color': '#c9a227',
        'instructions': 'Click a piece to select it, then click a highlighted square to move. The bot will respond automatically. Use the Undo button to take back moves. En passant, castling, and pawn promotion are all fully supported.',
        'controls': 'Mouse click — Select and move pieces | Ctrl+Z — Undo | Esc — Deselect',
        'difficulty': 'medium',
        'play_count': 68400,
        'rating': 4.8,
        'rating_count': 1920,
        'is_featured': True,
        'is_trending': True,
        'is_new': True,
        'tags': ['multiplayer', 'singleplayer', '2d', 'logic', 'html5'],
        'meta_keywords': 'chess game, chess online, play chess, chess vs computer, chess bot',
    },
    {
        'title': 'Flappy Bird',
        'slug': 'flappy-bird',
        'category': 'arcade',
        'description': 'The infamous Flappy Bird challenge! Tap to flap your wings and navigate through pipe gaps. Every tap counts — how far can you go without hitting a pipe?',
        'short_description': 'Tap to flap through endless pipe gaps!',
        'game_url': '/static/games/flappy/index.html',
        'thumbnail_color': '#fdcb6e',
        'instructions': 'Click or tap anywhere to make the bird flap its wings. Navigate through the gaps between pipes. Hitting any pipe or the ground ends the game.',
        'controls': 'Click / Tap / Space — Flap wings',
        'difficulty': 'hard',
        'play_count': 127400,
        'rating': 4.2,
        'rating_count': 3200,
        'is_featured': True,
        'is_trending': True,
        'is_new': False,
        'tags': ['singleplayer', '2d', 'arcade', 'html5', 'mobile', 'touch'],
        'meta_keywords': 'flappy bird, flappy game, pipe game, tap game',
    },
]


class Command(BaseCommand):
    help = 'Seed the database with categories and sample games'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding categories...')
        cat_objs = {}
        for name, slug, icon, color, desc, order in CATEGORIES:
            cat, _ = Category.objects.get_or_create(
                slug=slug,
                defaults={'name': name, 'icon': icon, 'color': color, 'description': desc, 'order': order}
            )
            cat_objs[slug] = cat
            self.stdout.write(f'  ✓ {name}')

        self.stdout.write('Seeding tags...')
        tag_objs = {}
        for tag_name in TAGS_LIST:
            tag, _ = Tag.objects.get_or_create(name=tag_name, defaults={'slug': tag_name})
            tag_objs[tag_name] = tag

        self.stdout.write('Seeding games...')
        for gdata in GAMES:
            tags = gdata.pop('tags', [])
            cat_slug = gdata.pop('category')
            gdata['category'] = cat_objs.get(cat_slug)
            game, created = Game.objects.get_or_create(
                slug=gdata['slug'],
                defaults=gdata
            )
            if created:
                for t in tags:
                    if t in tag_objs:
                        game.tags.add(tag_objs[t])
                self.stdout.write(f'  ✓ {game.title}')
            else:
                self.stdout.write(f'  - {game.title} (already exists)')

        self.stdout.write(self.style.SUCCESS('\nDone! Database seeded successfully.'))
