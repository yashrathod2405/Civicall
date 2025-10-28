#!/usr/bin/env python
import os
import sys
import django

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'civicall.settings')
django.setup()

from communities.models import UserProfile, User

def fix_missing_profiles():
    print("=== FIXING MISSING USER PROFILES ===\n")
    
    # Get all users
    users = User.objects.all()
    print(f"Found {users.count()} users in the database")
    
    fixed_count = 0
    already_ok_count = 0
    
    for user in users:
        username = user.username
        
        # Check if user has a profile
        if hasattr(user, 'profile'):
            print(f"✅ {username}: Already has profile ({user.profile.user_type})")
            already_ok_count += 1
            
            # Ensure superusers are managers
            if user.is_superuser and user.profile.user_type != 'manager':
                user.profile.user_type = 'manager'
                user.profile.save()
                print(f"   ↳ Updated {username} to manager role")
        else:
            # Create profile for user
            user_type = 'manager' if user.is_superuser else 'member'
            profile = UserProfile.objects.create(
                user=user,
                user_type=user_type
            )
            print(f"🔧 {username}: Created new profile ({user_type})")
            fixed_count += 1
    
    print("\n=== PROFILE FIX SUMMARY ===")
    print(f"Total users: {users.count()}")
    print(f"Already had profiles: {already_ok_count}")
    print(f"Fixed missing profiles: {fixed_count}")
    print("\nAll users now have profiles! ✅")

if __name__ == "__main__":
    fix_missing_profiles()