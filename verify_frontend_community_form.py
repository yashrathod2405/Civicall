#!/usr/bin/env python
import os
import sys
import json
import requests
from datetime import datetime

# Add the Django project to the path
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'civicall.settings')

# Setup Django
import django
django.setup()

# Import Django models
from django.contrib.auth.models import User
from communities.models import UserProfile, Community
from rest_framework_simplejwt.tokens import RefreshToken

def verify_frontend_form():
    print("=== VERIFYING FRONTEND COMMUNITY FORM SUBMISSION ===\n")
    
    # 1. Get admin user
    try:
        admin_user = User.objects.get(username='admin')
        print(f"Found admin user: {admin_user.username}")
        
        # Check if admin has a profile
        try:
            admin_profile = admin_user.profile
            print(f"Admin profile exists: {admin_profile.user_type}")
            
            # Ensure admin is a manager
            if admin_profile.user_type != 'manager':
                admin_profile.user_type = 'manager'
                admin_profile.save()
                print("Updated admin to manager type")
        except:
            # Create profile if it doesn't exist
            admin_profile = UserProfile.objects.create(
                user=admin_user,
                user_type='manager'
            )
            print("Created new manager profile for admin")
    except User.DoesNotExist:
        print("Admin user not found!")
        return
    
    # 2. Get JWT token for authentication
    refresh = RefreshToken.for_user(admin_user)
    access_token = str(refresh.access_token)
    
    # 3. Create test data that matches the frontend form
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    
    # This exactly matches the structure in Communities.js CreateCommunityModal
    frontend_form_data = {
        'name': f'Frontend Form Test {timestamp}',
        'description': 'Testing frontend form submission',
        'location': 'Test Location',
        'community_type': 'public',  # Valid value from dropdown
        'complaints_enabled': True,
        'notices_enabled': True,
        'events_enabled': True,
        'vehicles_enabled': False,
        'polls_enabled': True,
    }
    
    print("\n=== FRONTEND FORM DATA ===\n")
    print(json.dumps(frontend_form_data, indent=2))
    
    # 4. Make API request with the form data
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    api_url = 'http://localhost:8000/api/communities/'
    print(f"\nMaking API request to: {api_url}")
    
    try:
        response = requests.post(
            api_url,
            json=frontend_form_data,
            headers=headers
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Body: {response.text}")
        
        if response.status_code == 201:
            print("\n✅ Frontend form submission successful!")
            response_data = response.json()
            
            # Verify the community exists in the database
            try:
                community = Community.objects.get(id=response_data['id'])
                print(f"\nVerified community in database: {community.name} (ID: {community.id})")
                print(f"Community type: {community.community_type}")
                print(f"Admin: {community.admin.user.username}")
            except Community.DoesNotExist:
                print(f"ERROR: Could not find community with ID {response_data['id']} in database!")
        else:
            print("\n❌ Frontend form submission failed!")
    except Exception as e:
        print(f"Exception during API request: {str(e)}")
    
    # 5. Test with invalid community type
    print("\n=== TESTING WITH INVALID COMMUNITY TYPE ===\n")
    
    # Copy the form data and change to invalid type
    invalid_form_data = frontend_form_data.copy()
    invalid_form_data['name'] = f'Invalid Type Test {timestamp}'
    invalid_form_data['community_type'] = 'residential'  # Invalid value
    
    print("Invalid form data:")
    print(json.dumps(invalid_form_data, indent=2))
    
    try:
        response = requests.post(
            api_url,
            json=invalid_form_data,
            headers=headers
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Body: {response.text}")
        
        if response.status_code == 400:
            print("\n✅ Backend correctly rejected invalid community type!")
        else:
            print("\n❌ Backend did not reject invalid community type as expected!")
    except Exception as e:
        print(f"Exception during API request: {str(e)}")
    
    return "Verification completed"

if __name__ == "__main__":
    result = verify_frontend_form()
    print("\n=== VERIFICATION COMPLETED ===\n")
    print(result)