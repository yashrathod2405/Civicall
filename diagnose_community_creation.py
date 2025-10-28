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
from communities.models import UserProfile, Community
from communities.serializers import CommunityCreateSerializer

def diagnose_community_creation():
    print("\n=== DIAGNOSING COMMUNITY CREATION ISSUES ===\n")
    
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
    
    # 2. Create test community data (exactly as it would be sent from frontend)
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    test_community_data = {
        'name': f'Diagnostic Test Community {timestamp}',
        'description': 'This is a test community for diagnosis',
        'location': 'Test Location',
        'community_type': 'public',
        'complaints_enabled': True,
        'notices_enabled': True,
        'events_enabled': True,
        'vehicles_enabled': False,
        'polls_enabled': True,
    }
    
    print("\n=== COMMUNITY DATA ===\n")
    print(json.dumps(test_community_data, indent=2))
    
    # 3. Test serializer validation directly
    print("\n=== TESTING SERIALIZER VALIDATION ===\n")
    serializer = CommunityCreateSerializer(data=test_community_data)
    if serializer.is_valid():
        print("Serializer validation PASSED")
        print(f"Validated data: {serializer.validated_data}")
    else:
        print("Serializer validation FAILED")
        print(f"Errors: {serializer.errors}")
    
    # 4. Test direct API call with requests
    print("\n=== TESTING DIRECT API CALL ===\n")
    
    # Get a JWT token for authentication
    from rest_framework_simplejwt.tokens import RefreshToken
    refresh = RefreshToken.for_user(manager_user)
    access_token = str(refresh.access_token)
    
    # Make a direct HTTP request
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    api_url = 'http://127.0.0.1:8000/api/communities/'
    print(f"Making direct HTTP request to: {api_url}")
    
    try:
        response = requests.post(
            api_url,
            json=test_community_data,
            headers=headers
        )
        
        print(f"API Response Status: {response.status_code}")
        print(f"API Response Content: {response.text}")
        
        if response.status_code == 201:
            response_data = response.json()
            print(f"Community created successfully: {response_data['name']} (ID: {response_data['id']})")
            
            # Verify the community exists in the database
            community_id = response_data['id']
            try:
                community = Community.objects.get(id=community_id)
                print(f"\nVerified community in database: {community.name} (ID: {community.id})")
                print(f"Admin: {community.admin.user.username}")
                print(f"Type: {community.community_type}")
                print(f"Created at: {community.created_at}")
            except Community.DoesNotExist:
                print(f"ERROR: Could not find community with ID {community_id} in database!")
        else:
            print(f"Failed to create community: {response.text}")
    except Exception as e:
        print(f"Exception during HTTP request: {str(e)}")
        import traceback
        traceback.print_exc()
    
    # 5. Check frontend API call format
    print("\n=== CHECKING FRONTEND API CALL FORMAT ===\n")
    
    # This is what the frontend would typically send
    frontend_data = test_community_data.copy()
    
    print("Frontend data format:")
    print(json.dumps(frontend_data, indent=2))
    
    # Check if there are any differences between what we're testing and what the frontend sends
    from communities.views import CommunityViewSet
    from rest_framework.test import APIRequestFactory, force_authenticate
    
    factory = APIRequestFactory()
    request = factory.post('/api/communities/', frontend_data, format='json')
    force_authenticate(request, user=manager_user)
    
    view = CommunityViewSet.as_view({'post': 'create'})
    
    try:
        response = view(request)
        print(f"\nViewSet Response Status: {response.status_code}")
        if hasattr(response, 'data'):
            print(f"ViewSet Response Data: {response.data}")
        else:
            print("ViewSet Response has no data attribute")
    except Exception as e:
        print(f"Exception during ViewSet call: {str(e)}")
        import traceback
        traceback.print_exc()
    
    return "Diagnosis completed"

if __name__ == "__main__":
    result = diagnose_community_creation()
    print("\n=== DIAGNOSIS COMPLETED ===\n")
    print(result)