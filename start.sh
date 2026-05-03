#!/bin/bash
set -e
cd "$(dirname "$0")"

echo "🚀 Starting GameHub..."

python manage.py migrate --run-syncdb 2>&1
python manage.py seed_games 2>&1 || true

python -c "
import os, django
os.environ['DJANGO_SETTINGS_MODULE'] = 'gamehub.settings'
django.setup()
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@gamehub.com', 'admin123')
    print('✓ Admin user created: admin / admin123')
"

echo "✓ Starting server on port ${PORT:-8000}..."
python manage.py runserver 0.0.0.0:${PORT:-8000}
