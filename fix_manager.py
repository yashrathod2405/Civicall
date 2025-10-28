#!/usr/bin/env python3
"""
Quick Fix Script for Manager User Type
Run this script to set a user as manager
"""

import os
import sys
import django

# Add the backend directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'civicall.settings')
django.setup()

from django.contrib.auth.models import User
from communities.models import UserProfile

def fix_manager_user(username):
    """Set a user as manager"""
    try:
        # Find the user
        user = User.objects.get(username=username)
        print(f"✅ Found user: {user.username} (ID: {user.id})")
        
        # Get or create profile
        profile, created = UserProfile.objects.get_or_create(user=user)
        if created:
            print(f"✅ Created new profile for user")
        else:
            print(f"✅ Found existing profile")
        
        # Set as manager
        old_type = profile.user_type
        profile.user_type = 'manager'
        profile.save()
        
        print(f"✅ Updated user type: {old_type} → manager")
        print(f"✅ Is manager property: {profile.is_manager}")
        
        return True
        
    except User.DoesNotExist:
        print(f"❌ User '{username}' not found!")
        print("Available users:")
        for u in User.objects.all():
            print(f"  - {u.username}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def list_users():
    """List all users and their types"""
    print("\n📋 All Users:")
    print("-" * 50)
    for user in User.objects.all():
        try:
            profile = user.profile
            print(f"👤 {user.username:<15} | Type: {profile.user_type:<8} | Manager: {profile.is_manager}")
        except UserProfile.DoesNotExist:
            print(f"👤 {user.username:<15} | Type: {'NO PROFILE':<8} | Manager: False")

def main():
    print("🔧 Manager User Fix Script")
    print("=" * 40)
    
    if len(sys.argv) > 1:
        username = sys.argv[1]
        print(f"🎯 Setting user '{username}' as manager...")
        success = fix_manager_user(username)
        if success:
            print("\n✅ SUCCESS! User is now a manager.")
            print("🔄 Please refresh your browser and login again.")
    else:
        print("❌ Please provide a username!")
        print("Usage: python fix_manager.py <username>")
        print("\nExample: python fix_manager.py john")
        
        # Show available users
        list_users()
        
        # Interactive mode
        print("\n" + "=" * 40)
        username = input("Enter username to make manager (or press Enter to exit): ").strip()
        if username:
            success = fix_manager_user(username)
            if success:
                print("\n✅ SUCCESS! User is now a manager.")
                print("🔄 Please refresh your browser and login again.")

if __name__ == "__main__":
    main() 