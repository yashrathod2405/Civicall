#!/usr/bin/env python
import os
import sys
import django
import json
import requests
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
# Token import was causing an error - Django REST Framework token auth may not be configured
# from rest_framework.authtoken.models import Token

def debug_community_creation():
    print("\n=== DEBUGGING COMMUNITY CREATION ===\n")
    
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
    
    # 2. Create test community data
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    test_community_data = {
        'name': f'Debug Community {timestamp}',
        'description': 'This is a test community for debugging creation issues',
        'location': 'Test Location',
        'community_type': 'public',
        'complaints_enabled': True,
        'notices_enabled': True,
        'events_enabled': True,
        'vehicles_enabled': False,
        'polls_enabled': True,
    }
    
    print("\n=== COMMUNITY DATA ===\n")
    for key, value in test_community_data.items():
        print(f"{key}: {value}")
    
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
    
    # 6. Check the frontend API call format
    print("\n=== CHECKING FRONTEND API CALL FORMAT ===\n")
    
    # Create a new timestamp for this test
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    frontend_community_data = {
        'name': f'Frontend Debug Community {timestamp}',
        'description': 'This is a test community for debugging creation issues',
        'location': 'Test Location',
        'community_type': 'public',
        'complaints_enabled': True,
        'notices_enabled': True,
        'events_enabled': True,
        'vehicles_enabled': False,
        'polls_enabled': True,
    }
    
    print("Frontend API call would use this data:")
    print(json.dumps(frontend_community_data, indent=2))
    
    # 7. Check if there are any validation errors in the serializer
    print("\n=== CHECKING SERIALIZER VALIDATION ===\n")
    
    from communities.serializers import CommunityCreateSerializer
    
    serializer = CommunityCreateSerializer(data=test_community_data)
    if serializer.is_valid():
        print("Serializer validation passed!")
        print("Valid data:", serializer.validated_data)
    else:
        print("Serializer validation failed!")
        print("Errors:", serializer.errors)
    
    return "Debug completed"

if __name__ == "__main__":
    result = debug_community_creation()
    print("\n=== DEBUG COMPLETED ===\n")
    print(result)