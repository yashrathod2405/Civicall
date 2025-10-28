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
from django.contrib import admin

def check_admin_registration():
    print("=== CHECKING ADMIN REGISTRATION ===\n")
    
    # Check if Community model is registered in admin
    is_registered = Community in admin.site._registry
    print(f"Community model registered in admin: {is_registered}")
    
    if is_registered:
        print(f"Registered with: {admin.site._registry[Community].__class__.__name__}")
    
    # Count communities
    total_communities = Community.objects.count()
    print(f"\nTotal communities in database: {total_communities}")
    
    # List all communities
    print("\n=== ALL COMMUNITIES ===")
    for community in Community.objects.all():
        print(f"ID: {community.id} | Name: {community.name} | Admin: {community.admin.user.username} | Type: {community.community_type}")
    
    # Check admin users
    print("\n=== ADMIN USERS ===")
    for user in User.objects.filter(is_superuser=True):
        print(f"Username: {user.username} | Has profile: {hasattr(user, 'profile')}")
        if hasattr(user, 'profile'):
            print(f"  Profile type: {user.profile.user_type}")
            # Count communities managed by this admin
            count = Community.objects.filter(admin=user.profile).count()
            print(f"  Communities managed: {count}")
            if count > 0:
                print("  Communities:")
                for community in Community.objects.filter(admin=user.profile):
                    print(f"    - {community.name} (ID: {community.id})")

if __name__ == "__main__":
    check_admin_registration()