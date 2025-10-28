#!/usr/bin/env python
import os
import sys
import django

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'civicall.settings')
django.setup()

from communities.models import Community, UserProfile, User

def fix_admin_profile():
    print("=== FIXING ADMIN USER PROFILE ===")
    
    try:
        # Get the admin user
        admin_user = User.objects.filter(is_superuser=True).first()
        if not admin_user:
            print("No admin user found!")
            return
            
        print(f"Found admin user: {admin_user.username}")
        
        # Check if admin has profile
        if hasattr(admin_user, 'profile'):
            print(f"Admin already has profile: {admin_user.profile.user_type}")
            # Update to manager if needed
            if admin_user.profile.user_type != 'manager':
                admin_user.profile.user_type = 'manager'
                admin_user.profile.save()
                print("Updated admin profile to manager")
        else:
            # Create profile for admin
            profile = UserProfile.objects.create(
                user=admin_user,
                user_type='manager',
                phone_number='',
                address=''
            )
            print(f"Created admin profile: {profile.user_type}")
        
        # Verify all users have profiles
        print("\n=== VERIFYING ALL USERS ===")
        users = User.objects.all()
        for user in users:
            if hasattr(user, 'profile'):
                print(f"✅ {user.username}: {user.profile.user_type}")
            else:
                print(f"❌ {user.username}: No profile!")
                # Create profile for any user without one
                profile = UserProfile.objects.create(
                    user=user,
                    user_type='member',
                    phone_number='',
                    address=''
                )
                print(f"   Created profile: {profile.user_type}")
        
        print("\n=== ADMIN PROFILE FIXED ===")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    fix_admin_profile() 