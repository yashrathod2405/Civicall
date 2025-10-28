#!/usr/bin/env python
import os
import sys
import django

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'civicall.settings')
django.setup()

from communities.models import Community, UserProfile, User
from django.db import models

def test_community_visibility():
    print("=== TESTING COMMUNITY VISIBILITY ===")
    
    try:
        # Get all users
        users = User.objects.all()
        print(f"Total users: {users.count()}")
        
        # Get all communities
        communities = Community.objects.all()
        print(f"Total communities: {communities.count()}")
        
        for community in communities:
            print(f"\nCommunity: {community.name} (Type: {community.community_type})")
            print(f"  Admin: {community.admin.user.username}")
            
        # Test visibility for each user
        for user in users:
            if not hasattr(user, 'profile'):
                print(f"\n❌ {user.username}: No profile!")
                continue
                
            profile = user.profile
            print(f"\n👤 {user.username} ({profile.user_type}):")
            
            if profile.is_manager:
                # Managers can see all communities
                visible_communities = Community.objects.all()
                print(f"  ✅ Manager can see {visible_communities.count()} communities")
                for comm in visible_communities:
                    print(f"    - {comm.name}")
            else:
                # Members can see public communities, communities they're members of, and communities they're admin of
                visible_communities = Community.objects.filter(
                    models.Q(community_type='public') |
                    models.Q(members=profile, communitymembership__status='approved') |
                    models.Q(admin=profile)
                ).distinct()
                print(f"  ✅ Member can see {visible_communities.count()} communities")
                for comm in visible_communities:
                    print(f"    - {comm.name} ({comm.community_type})")
        
        print("\n=== VISIBILITY TEST COMPLETE ===")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_community_visibility() 