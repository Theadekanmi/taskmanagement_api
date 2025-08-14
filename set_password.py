import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'task_management_api.settings')
django.setup()

from django.contrib.auth.models import User

# Get the admin user
admin_user = User.objects.get(username='Adekanmi')

# Set the password
admin_user.set_password('Dolapomi1')
admin_user.save()

print(f"Password set successfully for user: {admin_user.username}")
print("You can now login to /admin/ with:")
print("Username: Adekanmi")
print("Password: Dolapomi1")
