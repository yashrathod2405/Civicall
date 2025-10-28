#!/usr/bin/env python
import os
import sys
import django

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'civicall.settings')
django.setup()

from rest_framework.pagination import PageNumberPagination
from django.conf import settings

def fix_pagination():
    print("=== FIXING PAGINATION SETTINGS ===\n")
    
    # Check current pagination settings
    print("Current REST Framework settings:")
    if hasattr(settings, 'REST_FRAMEWORK'):
        pagination_class = settings.REST_FRAMEWORK.get('DEFAULT_PAGINATION_CLASS')
        page_size = settings.REST_FRAMEWORK.get('PAGE_SIZE')
        print(f"DEFAULT_PAGINATION_CLASS: {pagination_class}")
        print(f"PAGE_SIZE: {page_size}")
    else:
        print("No REST_FRAMEWORK settings found")
    
    # Create a custom pagination class
    class LargeResultsSetPagination(PageNumberPagination):
        page_size = 100
        page_size_query_param = 'page_size'
        max_page_size = 1000
    
    # Update the settings
    if not hasattr(settings, 'REST_FRAMEWORK'):
        settings.REST_FRAMEWORK = {}
    
    settings.REST_FRAMEWORK['DEFAULT_PAGINATION_CLASS'] = 'rest_framework.pagination.PageNumberPagination'
    settings.REST_FRAMEWORK['PAGE_SIZE'] = 100
    
    print("\nUpdated REST Framework settings:")
    print(f"DEFAULT_PAGINATION_CLASS: {settings.REST_FRAMEWORK.get('DEFAULT_PAGINATION_CLASS')}")
    print(f"PAGE_SIZE: {settings.REST_FRAMEWORK.get('PAGE_SIZE')}")
    
    print("\nNote: These changes are temporary and will only affect the current running instance.")
    print("To make permanent changes, update the settings.py file.")

if __name__ == "__main__":
    fix_pagination()