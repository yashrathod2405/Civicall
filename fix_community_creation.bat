@echo off
echo ===================================
echo FIXING COMMUNITY CREATION ISSUES
echo ===================================
echo.

echo Step 1: Fixing missing user profiles...
python fix_missing_profiles.py
echo.

echo Step 2: Testing community creation...
python test_community_creation.py
echo.

echo ===================================
echo COMMUNITY CREATION FIX COMPLETED
echo ===================================

pause