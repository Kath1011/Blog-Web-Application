import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'web_project.settings')
django.setup()

from django.contrib.auth.models import User

# Create admin user
username = 'admin'
email = 'admin@example.com'
password = 'admin123'

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username, email, password)
    print(f"Admin user '{username}' created successfully!")
    print(f"Username: {username}")
    print(f"Password: {password}")
else:
    print(f"Admin user '{username}' already exists!")
    # Update password if needed
    user = User.objects.get(username=username)
    user.set_password(password)
    user.save()
    print(f"Password updated for '{username}'")
    print(f"Username: {username}")
    print(f"Password: {password}")

print("\nYou can now login at: http://localhost:8000/admin/")
