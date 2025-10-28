#!/usr/bin/env python
import os
import sys
import django
import json
from datetime import datetime

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'civicall.settings')
django.setup()

from django.contrib.auth.models import User
from communities.models import UserProfile, Community, CommunityMembership
from rest_framework.test import APIRequestFactory
from communities.views import CommunityViewSet
from rest_framework.authtoken.models import Token

def test_community_visibility():
    print("\n=== TESTING COMMUNITY VISIBILITY ===\n")
    
    # 1. Find or create a manager user
    try:
        manager_user = User.objects.get(username='admin')
        print(f"Using existing manager user: {manager_user.username}")
    except User.DoesNotExist:
        manager_user = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='adminpassword'
        )
        print(f"Created new manager user: {manager_user.username}")
    
    # Ensure user has a profile with manager type
    try:
        profile = manager_user.profile
        if profile.user_type != 'manager':
            profile.user_type = 'manager'
            profile.save()
            print(f"Updated {manager_user.username}'s profile to manager type")
        else:
            print(f"{manager_user.username} already has manager profile")
    except:
        profile = UserProfile.objects.create(
            user=manager_user,
            user_type='manager'
        )
        print(f"Created new profile for {manager_user.username} with manager type")
    
    # 2. Create a test community
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    test_community_data = {
        'name': f'Test Community Visibility {timestamp}',
        'description': 'This is a test community for visibility testing',
        'location': 'Test Location',
        'community_type': 'public',
        'complaints_enabled': True,
        'notices_enabled': True,
        'events_enabled': True,
        'vehicles_enabled': False,
        'polls_enabled': True,
    }
    
    # 3. Use the API to create the community
    factory = APIRequestFactory()
    request = factory.post('/api/communities/', test_community_data, format='json')
    request.user = manager_user
    
    # Force authentication for the request
    from rest_framework.test import force_authenticate
    force_authenticate(request, user=manager_user)
    
    # Simulate the API call
    view = CommunityViewSet.as_view({'post': 'create'})
    response = view(request)
    
    # 4. Check the response
    print(f"\nAPI Response Status: {response.status_code}")
    if response.status_code == 201:
        response_data = response.data
        print(f"Community created successfully: {response_data['name']} (ID: {response_data['id']})")
        community_id = response_data['id']
        
        # 5. Verify the community exists in the database
        try:
            community = Community.objects.get(id=community_id)
            print(f"\nVerified community in database: {community.name} (ID: {community.id})")
            print(f"Admin: {community.admin.user.username}")
            print(f"Type: {community.community_type}")
            print(f"Created at: {community.created_at}")
        except Community.DoesNotExist:
            print(f"ERROR: Could not find community with ID {community_id} in database!")
    else:
        print(f"Failed to create community: {response.data}")
    
    # 6. List all communities for verification
    print("\n=== ALL COMMUNITIES ===\n")
    all_communities = Community.objects.all()
    print(f"Total communities in database: {all_communities.count()}")
    
    for community in all_communities:
        print(f"ID: {community.id} | Name: {community.name} | Admin: {community.admin.user.username} | Type: {community.community_type}")
    
    # 7. Test community visibility through API
    print("\n=== TESTING API VISIBILITY ===\n")
    
    # Create a regular user to test visibility
    try:
        regular_user = User.objects.get(username='testuser')
        print(f"Using existing regular user: {regular_user.username}")
    except User.DoesNotExist:
        regular_user = User.objects.create_user(
            username='testuser',
            email='testuser@example.com',
            password='testpassword'
        )
        print(f"Created new regular user: {regular_user.username}")
    
    # Ensure regular user has a profile
    try:
        regular_profile = regular_user.profile
        print(f"{regular_user.username} already has profile")
    except:
        regular_profile = UserProfile.objects.create(
            user=regular_user,
            user_type='member'
        )
        print(f"Created new profile for {regular_user.username}")
    
    # Test API visibility for manager
    factory = APIRequestFactory()
    request = factory.get('/api/communities/?page_size=100')
    request.user = manager_user
    
    # Force authentication for the request
    from rest_framework.test import force_authenticate
    force_authenticate(request, user=manager_user)
    
    view = CommunityViewSet.as_view({'get': 'list'})
    response = view(request)
    
    print(f"Manager API Response Status: {response.status_code}")
    manager_communities = response.data.get('results', [])
    print(f"Communities visible to manager: {len(manager_communities)}")
    
    # Test API visibility for regular user
    request = factory.get('/api/communities/?page_size=100')
    request.user = regular_user
    
    # Force authentication for the request
    force_authenticate(request, user=regular_user)
    
    view = CommunityViewSet.as_view({'get': 'list'})
    response = view(request)
    
    print(f"Regular User API Response Status: {response.status_code}")
    regular_communities = response.data.get('results', [])
    print(f"Communities visible to regular user: {len(regular_communities)}")
    
    # 8. Check if the newly created community is in the response
    community_found = False
    for comm in regular_communities:
        if 'id' in comm and comm['id'] == community_id:
            community_found = True
            break
    
    print(f"Newly created community visible to regular user: {community_found}")
    
    return community_id

if __name__ == "__main__":
    community_id = test_community_visibility()
    print("\n=== TEST COMPLETED ===\n")