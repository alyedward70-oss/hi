import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fitness_tracker.settings.development')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# Check if superuser already exists
if User.objects.filter(email='admin@fitnesstracker.com').exists():
    print("Superuser already exists.")
else:
    # Create superuser using custom manager
    admin = User.objects.create_superuser(
        email='admin@fitnesstracker.com',
        password='FitnessAdmin2024!',
        first_name='Admin',
        last_name='User'
    )
    print(f"Superuser created: {admin.email}")
