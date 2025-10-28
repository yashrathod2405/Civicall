#!/usr/bin/env python
import os
import sys
import django
import json

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'civicall.settings')
django.setup()

from communities.models import Community, UserProfile, User
from communities.serializers import CommunityCreateSerializer
from rest_framework.test import APIRequestFactory
from communities.views import CommunityViewSet
from django.contrib.auth.models import AnonymousUser

def test_community_creation():
    print("=== TESTING COMMUNITY CREATION ===\n")
    
    # Get a manager user
    manager = None
    for user in User.objects.all():
        if hasattr(user, 'profile') and user.profile.is_manager:
            manager = user
            break
    
    if not manager:
        print("❌ No manager users found! Creating one...")
        admin = User.objects.filter(is_superuser=True).first()
        if admin and hasattr(admin, 'profile'):
            admin.profile.user_type = 'manager'
            admin.profile.save()
            manager = admin
            print(f"✅ Set admin user {admin.username} as manager")
        else:
            print("❌ No admin user with profile found. Please run fix_missing_profiles.py first")
            return
    
    print(f"✅ Using manager: {manager.username} (ID: {manager.id})")
    print(f"✅ Manager profile: {manager.profile.user_type}")
    
    # Create test data
    community_data = {
        'name': 'Test Community Creation',
        'description': 'A test community for verifying creation',
        'location': 'Test Location',
        'community_type': 'public',
        'complaints_enabled': True,
        'notices_enabled': True,
        'events_enabled': True,
        'vehicles_enabled': False,
        'polls_enabled': True,
    }
    
    print("\n=== TESTING API ENDPOINT ===")
    print(f"Creating community with data: {json.dumps(community_data, indent=2)}")
    
    # Create a request
    factory = APIRequestFactory()
    request = factory.post('/api/communities/', community_data, format='json')
    
    # Set up authentication
    from rest_framework.test import force_authenticate
    request.user = manager
    force_authenticate(request, user=manager)
    
    # Call the viewset
    view = CommunityViewSet.as_view({'post': 'create'})
    response = view(request)
    
    print(f"\nAPI Response Status: {response.status_code}")
    
    if response.status_code == 201:
        print("✅ Community created successfully!")
        print(f"Community data: {json.dumps(response.data, indent=2)}")
        
        # Verify in database
        community_id = response.data.get('id')
        if community_id:
            try:
                community = Community.objects.get(id=community_id)
                print(f"\n✅ Verified in database: {community.name} (ID: {community.id})")
                print(f"✅ Admin: {community.admin.user.username}")
                print(f"✅ Created at: {community.created_at}")
            except Community.DoesNotExist:
                print("❌ Could not find community in database!")
    else:
        print(f"❌ Failed to create community: {response.data}")
    
    # Count communities
    total_communities = Community.objects.count()
    manager_communities = Community.objects.filter(admin=manager.profile).count()
    
    print(f"\n=== COMMUNITY COUNTS ===")
    print(f"Total communities in database: {total_communities}")
    print(f"Communities managed by {manager.username}: {manager_communities}")

if __name__ == "__main__":
    test_community_creation()