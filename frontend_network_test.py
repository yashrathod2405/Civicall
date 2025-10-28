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

def test_frontend_network():
    print("\n=== TESTING FRONTEND NETWORK REQUESTS ===\n")
    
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
    
    # 2. Get JWT token for authentication
    from rest_framework_simplejwt.tokens import RefreshToken
    refresh = RefreshToken.for_user(manager_user)
    access_token = str(refresh.access_token)
    
    # 3. Test network requests with different content types
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    test_community_data = {
        'name': f'Network Test Community {timestamp}',
        'description': 'This is a test community for network testing',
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
    
    # Test with application/json content type
    print("\n=== TESTING WITH APPLICATION/JSON CONTENT TYPE ===\n")
    headers_json = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    try:
        response_json = requests.post(
            'http://127.0.0.1:8000/api/communities/',
            json=test_community_data,  # This will be JSON encoded
            headers=headers_json
        )
        
        print(f"Status Code: {response_json.status_code}")
        print(f"Response Headers: {dict(response_json.headers)}")
        print(f"Response Content: {response_json.text}")
        
        if response_json.status_code == 201:
            print("✅ JSON request successful")
        else:
            print("❌ JSON request failed")
    except Exception as e:
        print(f"Exception during JSON request: {str(e)}")
    
    # Test with form data content type
    print("\n=== TESTING WITH FORM DATA CONTENT TYPE ===\n")
    headers_form = {
        'Authorization': f'Bearer {access_token}',
    }
    
    # Convert boolean values to strings for form data
    form_data = test_community_data.copy()
    for key, value in form_data.items():
        if isinstance(value, bool):
            form_data[key] = str(value).lower()
    
    try:
        response_form = requests.post(
            'http://127.0.0.1:8000/api/communities/',
            data=form_data,  # This will be form encoded
            headers=headers_form
        )
        
        print(f"Status Code: {response_form.status_code}")
        print(f"Response Headers: {dict(response_form.headers)}")
        print(f"Response Content: {response_form.text}")
        
        if response_form.status_code == 201:
            print("✅ Form request successful")
        else:
            print("❌ Form request failed")
    except Exception as e:
        print(f"Exception during form request: {str(e)}")
    
    # Test with multipart/form-data content type
    print("\n=== TESTING WITH MULTIPART/FORM-DATA CONTENT TYPE ===\n")
    
    try:
        response_multipart = requests.post(
            'http://127.0.0.1:8000/api/communities/',
            files={'dummy': ('', '')},  # Dummy file to force multipart
            data=form_data,  # This will be multipart encoded
            headers=headers_form
        )
        
        print(f"Status Code: {response_multipart.status_code}")
        print(f"Response Headers: {dict(response_multipart.headers)}")
        print(f"Response Content: {response_multipart.text}")
        
        if response_multipart.status_code == 201:
            print("✅ Multipart request successful")
        else:
            print("❌ Multipart request failed")
    except Exception as e:
        print(f"Exception during multipart request: {str(e)}")
    
    # 4. Check the actual request being sent by the frontend
    print("\n=== ANALYZING FRONTEND REQUEST FORMAT ===\n")
    
    print("Frontend API call (from communitiesAPI.create):")  
    print("- URL: http://localhost:8000/api/communities/")
    print("- Method: POST")
    print("- Headers: Content-Type: application/json, Authorization: Bearer {token}")
    print("- Body: JSON object with community data")
    
    # 5. Check if there are any communities created during our tests
    print("\n=== CHECKING CREATED COMMUNITIES ===\n")
    
    communities = Community.objects.filter(name__startswith='Network Test Community')
    if communities.exists():
        print(f"Found {communities.count()} test communities:")
        for community in communities:
            print(f"- {community.name} (ID: {community.id})")
    else:
        print("No test communities found in database")
    
    return "Network testing completed"

if __name__ == "__main__":
    result = test_frontend_network()
    print("\n=== TESTING COMPLETED ===\n")
    print(result)