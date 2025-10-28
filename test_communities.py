#!/usr/bin/env python
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.civicall.settings')
django.setup()

from communities.models import Community, UserProfile, User
from django.contrib.auth.models import User

print("=== COMMUNITY DATABASE TEST ===")

# Check all users
print("\n1. All Users:")
users = User.objects.all()
for user in users:
    print(f"  - {user.username} (ID: {user.id})")
    if hasattr(user, 'profile'):
        print(f"    Profile: {user.profile.user_type} (is_manager: {user.profile.is_manager})")
    else:
        print(f"    No profile found!")

# Check all communities
print("\n2. All Communities:")
communities = Community.objects.all()
print(f"  Total communities: {communities.count()}")
for community in communities:
    print(f"  - {community.name} (ID: {community.id})")
    print(f"    Admin: {community.admin.user.username}")
    print(f"    Type: {community.community_type}")
    print(f"    Created: {community.created_at}")

# Check user profiles
print("\n3. All User Profiles:")
profiles = UserProfile.objects.all()
for profile in profiles:
    print(f"  - {profile.user.username}: {profile.user_type} (is_manager: {profile.is_manager})")

print("\n=== TEST COMPLETE ===") 