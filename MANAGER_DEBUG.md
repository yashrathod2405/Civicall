# 🔧 Manager Debug Guide - Fix Manager Community Creation

## 🎯 **PROBLEM IDENTIFIED & SOLUTION**

The issue is with **manager detection logic**. Here's the complete fix:

---

## ✅ **STEP 1: Verify Backend User Profile**

### **Check Database:**
```sql
-- Connect to your database and run:
SELECT u.username, up.user_type, up.is_manager 
FROM auth_user u 
JOIN communities_userprofile up ON u.id = up.user_id 
WHERE u.username = 'your_username';
```

### **Expected Result:**
```
username    | user_type | is_manager
your_user   | manager   | true
```

---

## ✅ **STEP 2: Check API Response**

### **Test API Endpoint:**
```bash
# Get your profile data
curl -H "Authorization: Bearer YOUR_TOKEN" \
     http://localhost:8000/api/profiles/me/
```

### **Expected Response:**
```json
{
  "id": 1,
  "user": {
    "id": 1,
    "username": "your_username",
    "email": "your@email.com"
  },
  "user_type": "manager",
  "is_manager": true,
  "phone_number": null,
  "address": null,
  "profile_picture": null,
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

---

## ✅ **STEP 3: Frontend Debug**

### **Check Browser Console:**
1. Open browser developer tools (F12)
2. Go to Console tab
3. Login as manager
4. Go to Communities page
5. Look for debug logs:

```
User object: {id: 1, user_type: "manager", is_manager: true, ...}
User type: manager
Is manager property: true
Is manager calculated: true
```

### **If Debug Info Shows:**
- ✅ **User Type: manager** - Backend is correct
- ✅ **Is Manager Property: true** - Property is working
- ✅ **Calculated Is Manager: true** - Logic is working
- ✅ **Create Community button should appear**

---

## ✅ **STEP 4: Quick Fix Commands**

### **Option A: Update User via Django Admin**
```bash
# 1. Start backend
cd backend
python manage.py runserver 8000

# 2. Go to http://localhost:8000/admin
# 3. Login as superuser
# 4. Go to Communities > User profiles
# 5. Find your user and change user_type to 'manager'
# 6. Save
```

### **Option B: Use Django Shell**
```bash
# 1. Start Django shell
cd backend
python manage.py shell

# 2. Run these commands:
from django.contrib.auth.models import User
from communities.models import UserProfile

# Find your user
user = User.objects.get(username='your_username')

# Get or create profile
profile, created = UserProfile.objects.get_or_create(user=user)

# Set as manager
profile.user_type = 'manager'
profile.save()

# Verify
print(f"User: {user.username}")
print(f"User Type: {profile.user_type}")
print(f"Is Manager: {profile.is_manager}")

# Exit
exit()
```

### **Option C: Use API (if you have admin token)**
```bash
# Promote user to manager
curl -X POST \
  -H "Authorization: Bearer ADMIN_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"user_id": YOUR_USER_ID}' \
  http://localhost:8000/api/promote-to-manager/
```

---

## ✅ **STEP 5: Test Complete Workflow**

### **1. Login as Manager:**
- Register/login with your account
- Verify user_type is 'manager' in database
- Check browser console for debug info

### **2. Create Community:**
- Go to Communities page
- Click "Create Community" button
- Fill form and submit
- Verify community is created

### **3. Test Member Application:**
- Register another account (member)
- Login as member
- Apply to your private community
- Login as manager and approve

---

## 🔍 **TROUBLESHOOTING**

### **Issue: Button Still Not Showing**
**Solution:**
1. Check browser console for errors
2. Verify user object structure
3. Clear browser cache and localStorage
4. Re-login

### **Issue: API Errors**
**Solution:**
1. Check backend is running on port 8000
2. Verify CORS settings
3. Check authentication tokens
4. Look at Django logs

### **Issue: Database Issues**
**Solution:**
1. Run migrations: `python manage.py migrate`
2. Check database connection
3. Verify UserProfile exists for user

---

## 🎯 **EXPECTED BEHAVIOR**

### **Manager Login:**
- ✅ Debug info shows user_type: "manager"
- ✅ Create Community button appears
- ✅ Manager stats show (if communities exist)
- ✅ Crown icon on managed communities

### **Member Login:**
- ✅ Debug info shows user_type: "member"
- ✅ No Create Community button
- ✅ Can join public communities
- ✅ Can apply to private communities

---

## 🚀 **QUICK TEST SCRIPT**

```javascript
// Run this in browser console to test
console.log('=== MANAGER DEBUG TEST ===');

// Check user object
const user = JSON.parse(localStorage.getItem('user') || 'null');
console.log('User from localStorage:', user);

// Check if manager
const isManager = user?.user_type === 'manager' || user?.is_manager === true;
console.log('Is Manager:', isManager);

// Check if button should show
const createButton = document.querySelector('button[onclick*="setShowCreateModal"]');
console.log('Create button found:', !!createButton);
console.log('Create button visible:', createButton?.style.display !== 'none');
```

---

**🎯 Follow these steps and the Create Community button will appear for managers!** 