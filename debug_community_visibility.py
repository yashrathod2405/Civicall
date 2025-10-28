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

# Import Django models and utilities
from django.contrib.auth.models import User
from communities.models import Community, UserProfile, CommunityMembership
from communities.views import CommunityViewSet
from rest_framework.test import APIRequestFactory, force_authenticate
from rest_framework.response import Response
from rest_framework import status

def debug_community_visibility():
    print("\n=== DEBUGGING COMMUNITY VISIBILITY ===\n")
    
    # 1. Get all communities
    all_communities = Community.objects.all().order_by('-created_at')
    print(f"Total communities in database: {all_communities.count()}")
    
    # 2. Get or create test users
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
    
    # 3. Ensure users have profiles
    try:
        manager_profile = manager_user.profile
        print(f"{manager_user.username} already has manager profile")
    except:
        manager_profile = UserProfile.objects.create(
            user=manager_user,
            user_type='manager'
        )
        print(f"Created new manager profile for {manager_user.username}")
    
    try:
        regular_profile = regular_user.profile
        print(f"{regular_user.username} already has profile")
    except:
        regular_profile = UserProfile.objects.create(
            user=regular_user,
            user_type='member'
        )
        print(f"Created new profile for {regular_user.username}")
    
    # 4. Create a test community
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    test_community_name = f"Debug Community {timestamp}"
    
    test_community_data = {
        'name': test_community_name,
        'description': 'A test community for debugging visibility issues',
        'location': 'Test Location',
        'community_type': 'public',
        'complaints_enabled': True,
        'notices_enabled': True,
        'events_enabled': True,
        'vehicles_enabled': False,
        'polls_enabled': True,
    }
    
    # Create the community via API
    factory = APIRequestFactory()
    request = factory.post('/api/communities/', test_community_data, format='json')
    request.user = manager_user
    force_authenticate(request, user=manager_user)
    
    view = CommunityViewSet.as_view({'post': 'create'})
    response = view(request)
    
    print(f"\nAPI Response Status: {response.status_code}")
    if response.status_code == 201:
        response_data = response.data
        print(f"Community created successfully: {response_data['name']} (ID: {response_data['id']})")
        community_id = response_data['id']
        
        # Verify the community exists in the database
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
        return
    
    # 5. Test API visibility for different users
    print("\n=== TESTING API VISIBILITY ===\n")
    
    # Test for manager
    factory = APIRequestFactory()
    request = factory.get('/api/communities/?page_size=100')
    request.user = manager_user
    force_authenticate(request, user=manager_user)
    
    view = CommunityViewSet.as_view({'get': 'list'})
    response = view(request)
    
    print(f"Manager API Response Status: {response.status_code}")
    if response.status_code == 200:
        manager_communities = response.data.get('results', [])
        print(f"Communities visible to manager: {len(manager_communities)}")
        
        # Check if the new community is in the results
        new_community_visible = any(c['id'] == community_id for c in manager_communities)
        print(f"Newly created community visible to manager: {new_community_visible}")
        
        # Print the first few communities for debugging
        print("\nFirst 3 communities visible to manager:")
        for i, comm in enumerate(manager_communities[:3]):
            print(f"{i+1}. {comm['name']} (ID: {comm['id']}, Type: {comm['community_type']})")
    else:
        print(f"Error getting communities for manager: {response.data}")
    
    # Test for regular user
    factory = APIRequestFactory()
    request = factory.get('/api/communities/?page_size=100')
    request.user = regular_user
    force_authenticate(request, user=regular_user)
    
    view = CommunityViewSet.as_view({'get': 'list'})
    response = view(request)
    
    print(f"\nRegular User API Response Status: {response.status_code}")
    if response.status_code == 200:
        regular_communities = response.data.get('results', [])
        print(f"Communities visible to regular user: {len(regular_communities)}")
        
        # Check if the new community is in the results
        new_community_visible = any(c['id'] == community_id for c in regular_communities)
        print(f"Newly created community visible to regular user: {new_community_visible}")
        
        # Print the first few communities for debugging
        print("\nFirst 3 communities visible to regular user:")
        for i, comm in enumerate(regular_communities[:3]):
            print(f"{i+1}. {comm['name']} (ID: {comm['id']}, Type: {comm['community_type']})")
        
        # If the community is not visible, check why
        if not new_community_visible:
            print("\n=== DEBUGGING WHY COMMUNITY IS NOT VISIBLE ===\n")
            print(f"Community ID to find: {community_id}")
            print(f"Community type: {community.community_type}")
            
            # Check if user is a member
            is_member = CommunityMembership.objects.filter(
                community=community,
                user_profile=regular_profile,
                status='approved'
            ).exists()
            print(f"Is regular user an approved member? {is_member}")
            
            # Check if user is admin
            is_admin = (community.admin == regular_profile)
            print(f"Is regular user the admin? {is_admin}")
            
            # Check if community is public
            is_public = (community.community_type == 'public')
            print(f"Is community public? {is_public}")
            
            # Check the queryset directly
            from django.db import models
            direct_query = Community.objects.filter(
                models.Q(community_type='public') |
                models.Q(members=regular_profile, communitymembership__status='approved') |
                models.Q(admin=regular_profile)
            ).distinct()
            
            community_in_query = direct_query.filter(id=community_id).exists()
            print(f"Is community found in direct query? {community_in_query}")
            
            # Check pagination
            print(f"\nPagination settings:")
            from django.conf import settings
            if hasattr(settings, 'REST_FRAMEWORK'):
                pagination_class = settings.REST_FRAMEWORK.get('DEFAULT_PAGINATION_CLASS')
                page_size = settings.REST_FRAMEWORK.get('PAGE_SIZE')
                print(f"DEFAULT_PAGINATION_CLASS: {pagination_class}")
                print(f"PAGE_SIZE: {page_size}")
            else:
                print("No REST_FRAMEWORK settings found")
    else:
        print(f"Error getting communities for regular user: {response.data}")
    
    print("\n=== DEBUG COMPLETED ===\n")

if __name__ == "__main__":
    debug_community_visibility()