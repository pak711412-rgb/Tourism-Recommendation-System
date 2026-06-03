import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tours.settings')
django.setup()

from myapp.models import CustomUser

if not CustomUser.objects.filter(email='admin@example.com').exists():
    CustomUser.objects.create_superuser('admin@example.com', 'admin123')
    print('✓ Superuser created: admin@example.com / admin123')
else:
    print('✓ Superuser already exists')
