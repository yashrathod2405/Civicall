# Civicall - Community Platform Documentation

## Overview

Civicall is a comprehensive community-centric grievance and engagement platform designed for residential communities, hostels, housing societies, college campuses, and gated communities. The platform facilitates structured communication, issue resolution, and community engagement through various modules.

## Features

### Core Features

1. **User Management**
   - Role-based access (Manager/Member)
   - User profiles with contact information
   - Authentication with JWT tokens

2. **Community Management**
   - Public and private communities
   - Community creation and configuration
   - Member approval workflows
   - Feature enablement per community

3. **Complaint System**
   - Submit and track complaints
   - Priority levels (Normal, Urgent, Critical)
   - Status tracking (Open, In Progress, Resolved)
   - Category management
   - Duplicate detection
   - AI-powered writing assistance

4. **Notice Board**
   - Create and manage notices
   - Pin important notices
   - File attachments support
   - AI-powered content generation

5. **Events Management**
   - Create community events
   - RSVP functionality
   - Event scheduling and reminders

6. **Vehicle Registration**
   - Vehicle registration system
   - Community vehicle tracking
   - Registration number management

7. **Polling System**
   - Yes/No and multiple choice polls
   - Voting and result visualization
   - Community decision making

8. **AI Integration**
   - Grammar correction
   - Text rewriting and enhancement
   - Complaint description improvement
   - Notice content generation

## Technical Architecture

### Backend (Django + Django REST Framework)

**Technology Stack:**
- Django 4.2.7
- Django REST Framework 3.14.0
- JWT Authentication
- SQLite Database (configurable)
- Google Gemini AI API

**Key Components:**
- `communities/` - User profiles and community management
- `complaints/` - Complaint system with categories
- `notices/` - Notice board functionality
- `events/` - Event management and RSVPs
- `vehicles/` - Vehicle registration system
- `polls/` - Polling and voting system
- `ai_features/` - AI-powered text enhancement

### Frontend (React.js + Tailwind CSS)

**Technology Stack:**
- React 18.2.0
- React Router DOM 6.3.0
- Tailwind CSS 3.3.0
- React Query for state management
- Axios for API communication
- Lucide React for icons

**Key Components:**
- Authentication system
- Responsive dashboard
- Community management interface
- Complaint submission and tracking
- Notice board interface
- Event management
- Vehicle registration
- Polling interface

## Installation & Setup

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Quick Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd Civicall
   ```

2. **Run the setup script:**
   ```bash
   # Linux/Mac
   chmod +x setup.sh
   ./setup.sh
   
   # Windows
   setup.bat
   ```

3. **Manual Setup (if needed):**

   **Backend:**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   cp env.example .env
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```

   **Frontend:**
   ```bash
   cd frontend
   npm install
   cp env.example .env
   ```

### Environment Configuration

**Backend (.env):**
```
SECRET_KEY=your-django-secret-key
DEBUG=True
GEMINI_API_KEY=AIzaSyDe7oObZRdPlEQ-9I0r5DAAsz5ZDqwpxR8
```

**Frontend (.env):**
```
REACT_APP_API_URL=http://localhost:8000/api
REACT_APP_GEMINI_API_KEY=AIzaSyDe7oObZRdPlEQ-9I0r5DAAsz5ZDqwpxR8
```

## Running the Application

### Development Mode

1. **Start Backend:**
   ```bash
   cd backend
   source venv/bin/activate  # Windows: venv\Scripts\activate
   python manage.py runserver
   ```

2. **Start Frontend:**
   ```bash
   cd frontend
   npm start
   ```

3. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000/api
   - Admin Panel: http://localhost:8000/admin

### Production Deployment

1. **Backend:**
   ```bash
   cd backend
   python manage.py collectstatic
   python manage.py migrate
   gunicorn civicall.wsgi:application
   ```

2. **Frontend:**
   ```bash
   cd frontend
   npm run build
   # Serve the build folder with nginx or similar
   ```

## API Documentation

### Authentication Endpoints

- `POST /api/auth/login/` - User login
- `POST /api/auth/refresh/` - Refresh JWT token
- `POST /api/auth/register/` - User registration

### Community Endpoints

- `GET /api/communities/` - List communities
- `POST /api/communities/` - Create community
- `GET /api/communities/{id}/` - Get community details
- `POST /api/communities/{id}/join/` - Join public community
- `POST /api/communities/{id}/apply/` - Apply to private community

### Complaint Endpoints

- `GET /api/complaints/` - List complaints
- `POST /api/complaints/` - Create complaint
- `GET /api/complaints/{id}/` - Get complaint details
- `PUT /api/complaints/{id}/` - Update complaint
- `POST /api/complaints/{id}/resolve/` - Resolve complaint

### AI Endpoints

- `POST /api/ai/rewrite/` - Rewrite text with AI
- `POST /api/ai/grammar/` - Fix grammar with AI
- `POST /api/ai/enhance-complaint/` - Enhance complaint description
- `POST /api/ai/generate-notice/` - Generate notice content

## User Roles & Permissions

### Manager
- Create and manage communities
- Approve member applications
- Manage complaint categories
- Create notices and events
- View analytics and reports
- Enable/disable community features

### Member
- Join public communities
- Apply to private communities
- Submit complaints
- View notices and events
- Participate in polls
- Register vehicles

## Database Schema

### Key Models

1. **UserProfile**
   - User type (Manager/Member)
   - Contact information
   - Profile picture

2. **Community**
   - Name, description, location
   - Type (Public/Private)
   - Admin and members
   - Enabled features

3. **Complaint**
   - Title, description, category
   - Priority and status
   - Submitted by and resolved by
   - Image attachments

4. **Notice**
   - Title, message, attachments
   - Pinned status
   - Posted by

5. **Event**
   - Title, description, venue
   - Date and time
   - RSVP functionality

## AI Integration

The platform integrates Google Gemini AI for:

1. **Text Enhancement**
   - Grammar correction
   - Professional rewriting
   - Content improvement

2. **Smart Features**
   - Duplicate complaint detection
   - Automated content generation
   - Writing assistance

## Security Features

- JWT-based authentication
- Role-based access control
- Input validation and sanitization
- CORS configuration
- Secure file uploads
- API rate limiting

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review the API endpoints

## Roadmap

### Phase 1 (Current)
- ✅ Basic community management
- ✅ Complaint system
- ✅ Notice board
- ✅ User authentication

### Phase 2 (Planned)
- 🔄 Advanced AI features
- 🔄 Mobile app
- 🔄 Real-time notifications
- 🔄 Advanced analytics

### Phase 3 (Future)
- 📋 Multi-language support
- 📋 Advanced reporting
- 📋 Integration APIs
- 📋 Advanced security features 