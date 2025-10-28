#!/usr/bin/env python
import os
import sys
import django

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'civicall.settings')
django.setup()

from django.contrib.auth.models import User
from communities.models import UserProfile

# Check if admin user exists
try:
    admin_user = User.objects.get(username='admin')
    print(f"Admin user already exists: {admin_user.username}")
    
    # Reset admin password
    admin_user.set_password('adminpassword')
    admin_user.save()
    print("Reset admin password to 'adminpassword'")
    
    # Check if admin has a profile
    try:
        profile = UserProfile.objects.get(user=admin_user)
        print(f"Admin profile exists: {profile.user_type}")
        
        # Ensure admin is a manager
        if profile.user_type != 'manager':
            profile.user_type = 'manager'
            profile.save()
            print("Updated admin profile to manager type")
    except UserProfile.DoesNotExist:
        print("Admin has no profile! Creating one...")
        profile = UserProfile.objects.create(
            user=admin_user,
            user_type='manager'
        )
        profile.save()
        print("Created admin profile with manager type")
        
except User.DoesNotExist:
    print("Admin user not found! Creating new admin user...")
    admin_user = User.objects.create_superuser(
        username='admin',
        email='admin@example.com',
        password='adminpassword'
    )
    print(f"Created new admin user: {admin_user.username}")
    
    # Create admin profile
    profile = UserProfile.objects.create(
        user=admin_user,
        user_type='manager'
    )
    profile.save()
    print("Created admin profile with manager type")

print("\nAdmin user setup complete!")
print("Username: admin")
print("Password: adminpassword")