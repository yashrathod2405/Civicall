#!/usr/bin/env python
import os
import sys
import django
from django.db import models

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'civicall.settings')
django.setup()

from communities.models import Community, UserProfile, User

def test_community_creation():
    print("=== TESTING COMMUNITY CREATION ===")
    
    # Get the first user (assuming it's a manager)
    try:
        user = User.objects.first()
        if not user:
            print("No users found in database!")
            return
            
        print(f"Testing with user: {user.username}")
        
        # Check if user has profile
        if not hasattr(user, 'profile'):
            print("User has no profile!")
            return
            
        profile = user.profile
        print(f"User profile: {profile.user_type} (is_manager: {profile.is_manager})")
        
        # Create a test community
        community_data = {
            'name': 'Test Community Debug',
            'description': 'A test community for debugging',
            'location': 'Test Location',
            'community_type': 'public',
            'complaints_enabled': True,
            'notices_enabled': True,
            'events_enabled': True,
            'vehicles_enabled': False,
            'polls_enabled': True,
        }
        
        print(f"Creating community with data: {community_data}")
        
        # Create the community
        community = Community.objects.create(
            admin=profile,
            **community_data
        )
        
        print(f"Community created successfully: {community}")
        print(f"Community ID: {community.id}")
        print(f"Community admin: {community.admin.user.username}")
        
        # Test retrieval
        all_communities = Community.objects.all()
        print(f"Total communities in database: {all_communities.count()}")
        
        for comm in all_communities:
            print(f"  - {comm.name} (ID: {comm.id}) - Admin: {comm.admin.user.username}")
        
        # Test manager query
        if profile.is_manager:
            manager_communities = Community.objects.all()
            print(f"Manager can see {manager_communities.count()} communities")
        else:
            member_communities = Community.objects.filter(
                models.Q(community_type='public') |
                models.Q(members=profile, communitymembership__status='approved')
            ).distinct()
            print(f"Member can see {member_communities.count()} communities")
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_community_creation() 