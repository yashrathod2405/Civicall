import os
import sys
import django
import json
import requests
from datetime import datetime

# Set up Django environment
sys.path.append('backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'civicall.settings')
django.setup()

# Import Django models
from django.contrib.auth.models import User
from communities.models import Community, UserProfile

# Function to get JWT token
def get_token(username, password):
    url = 'http://localhost:8000/api/auth/login/'
    data = {
        'username': username,
        'password': password
    }
    response = requests.post(url, data=data)
    if response.status_code == 200:
        return response.json()['access']
    else:
        print(f"Failed to get token: {response.status_code} - {response.text}")
        return None

# Function to create a community with detailed error logging
def create_community(token, data):
    url = 'http://localhost:8000/api/communities/'
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }
    
    print("\n=== REQUEST DETAILS ===")
    print(f"URL: {url}")
    print(f"Headers: {headers}")
    print(f"Data: {json.dumps(data, indent=2)}")
    
    response = requests.post(url, headers=headers, json=data)
    
    print("\n=== RESPONSE DETAILS ===")
    print(f"Status Code: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    print(f"Response Body: {response.text}")
    
    if response.status_code == 201:
        print("\n✅ Community created successfully!")
        return True
    else:
        print(f"\n❌ Failed to create community: {response.status_code}")
        return False

# Main function
def main():
    # Check if admin user exists
    try:
        admin_user = User.objects.get(username='admin')
        print(f"Found admin user: {admin_user.username}")
        
        # Check if admin has a profile
        try:
            profile = UserProfile.objects.get(user=admin_user)
            print(f"Admin profile exists: {profile.user_type}")
        except UserProfile.DoesNotExist:
            print("Admin has no profile! Creating one...")
            profile = UserProfile.objects.create(
                user=admin_user,
                user_type='manager'
            )
            profile.save()
            print("Created admin profile with manager type")
    except User.DoesNotExist:
        print("Admin user not found!")
        return
    
    # Get token
    token = get_token('admin', 'adminpassword')
    if not token:
        print("Failed to get token. Exiting.")
        return
    
    # Create test community data
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    community_data = {
        "name": f"Test Community {timestamp}",
        "description": "A test community created to debug Bad Request errors",
        "location": "Test Location",
        "community_type": "public",  # Valid choices are 'public' or 'private'
        "complaints_enabled": True,
        "notices_enabled": True,
        "events_enabled": True,
        "vehicles_enabled": True,
        "polls_enabled": True
    }
    
    # Try to create community
    success = create_community(token, community_data)
    
    # Check if community was created in database
    if success:
        try:
            community = Community.objects.get(name=community_data['name'])
            print(f"\nVerified community in database: {community.name} (ID: {community.id})")
        except Community.DoesNotExist:
            print("\nCommunity not found in database despite successful API response!")

if __name__ == "__main__":
    main()