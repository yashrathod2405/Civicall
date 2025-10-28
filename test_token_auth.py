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

def test_token_auth():
    print("\n=== TESTING TOKEN AUTHENTICATION ===\n")
    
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
    
    print(f"Generated JWT token: {access_token}")
    
    # 3. Test token authentication with a simple GET request
    print("\n=== TESTING GET REQUEST WITH TOKEN ===\n")
    
    headers = {
        'Authorization': f'Bearer {access_token}',
    }
    
    try:
        response = requests.get(
            'http://127.0.0.1:8000/api/communities/',
            headers=headers
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print(f"Response Content Length: {len(response.text)} characters")
        print(f"First 200 characters of response: {response.text[:200]}...")
        
        if response.status_code == 200:
            print("✅ GET request with token successful")
        else:
            print("❌ GET request with token failed")
    except Exception as e:
        print(f"Exception during GET request: {str(e)}")
    
    # 4. Test token authentication with a POST request
    print("\n=== TESTING POST REQUEST WITH TOKEN ===\n")
    
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    test_community_data = {
        'name': f'Token Test Community {timestamp}',
        'description': 'This is a test community for token testing',
        'location': 'Test Location',
        'community_type': 'public',
        'complaints_enabled': True,
        'notices_enabled': True,
        'events_enabled': True,
        'vehicles_enabled': False,
        'polls_enabled': True,
    }
    
    headers_json = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    try:
        response = requests.post(
            'http://127.0.0.1:8000/api/communities/',
            json=test_community_data,
            headers=headers_json
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print(f"Response Content: {response.text}")
        
        if response.status_code == 201:
            print("✅ POST request with token successful")
            response_data = response.json()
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
            print("❌ POST request with token failed")
    except Exception as e:
        print(f"Exception during POST request: {str(e)}")
    
    # 5. Test with an invalid token
    print("\n=== TESTING WITH INVALID TOKEN ===\n")
    
    invalid_headers = {
        'Authorization': 'Bearer invalid_token_here',
    }
    
    try:
        response = requests.get(
            'http://127.0.0.1:8000/api/communities/',
            headers=invalid_headers
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print(f"Response Content: {response.text}")
        
        if response.status_code == 401:
            print("✅ Invalid token correctly rejected")
        else:
            print("❌ Invalid token test failed")
    except Exception as e:
        print(f"Exception during invalid token test: {str(e)}")
    
    # 6. Test with no token
    print("\n=== TESTING WITH NO TOKEN ===\n")
    
    try:
        response = requests.get('http://127.0.0.1:8000/api/communities/')
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print(f"Response Content: {response.text}")
        
        if response.status_code == 401:
            print("❌ No token request should be allowed for public communities")
        else:
            print("✅ No token request allowed (expected for public communities)")
    except Exception as e:
        print(f"Exception during no token test: {str(e)}")
    
    return "Token authentication testing completed"

if __name__ == "__main__":
    result = test_token_auth()
    print("\n=== TESTING COMPLETED ===\n")
    print(result)