# Learning Management System (LMS)

A full-stack Learning Management System built with React.js frontend and Flask backend, featuring YouTube video integration and comprehensive course management.

## Features

### 🔐 Authentication
- User registration and login
- JWT-based authentication
- Role-based access (Student, Instructor, Admin)

### 📚 Course Management
- Create and manage courses with sections and lessons
- Course categorization and metadata
- Instructor assignment

### 🎥 YouTube Integration
- Embed YouTube videos directly in lessons
- No video storage required - only URLs stored
- Responsive video player

### 📊 Progress Tracking
- Track lesson completion
- Calculate course progress percentages
- Last watched lesson tracking

### 🎓 Enrollment System
- Student course enrollment
- Enrollment history and management

## Tech Stack

### Frontend
- **React.js** - UI framework
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **CSS3** - Styling with responsive design

### Backend
- **Flask** - Web framework
- **SQLAlchemy** - ORM
- **JWT** - Authentication
- **Flask-CORS** - Cross-origin resource sharing

### Database
- **MySQL** - Primary database

## Project Structure

```
LMS/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── models.py           # Database models
│   ├── config.py           # Configuration settings
│   ├── requirements.txt    # Python dependencies
│   └── database.sql       # Database schema
├── frontend/
│   ├── public/
│   │   ├── index.html      # Main HTML file
│   │   └── manifest.json  # PWA manifest
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── contexts/       # React contexts
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── App.js          # Main App component
│   │   └── App.css         # Global styles
│   └── package.json        # Node.js dependencies
└── README.md               # This file
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 14+
- MySQL 5.7+

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up MySQL database**
   ```bash
   mysql -u root -p < database.sql
   ```

4. **Update database configuration**
   - Edit `config.py`
   - Update `SQLALCHEMY_DATABASE_URI` with your MySQL credentials

5. **Run Flask application**
   ```bash
   python app.py
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies**
   ```bash
   npm install
   ```

3. **Start React development server**
   ```bash
   npm start
   ```

## API Endpoints

### Authentication
- `POST /signup` - User registration
- `POST /login` - User login
- `GET /verify-token` - Token verification

### Courses
- `GET /courses` - Get all courses
- `GET /courses/:id` - Get course details
- `GET /courses/:course_id/lessons` - Get course lessons (enrolled users only)

### Lessons
- `GET /lesson/:lesson_id` - Get lesson details (enrolled users only)

### Enrollment
- `POST /enroll` - Enroll in course
- `GET /enrollments` - Get user enrollments

### Progress
- `POST /progress/update` - Update lesson progress
- `GET /progress/:course_id` - Get course progress

### Sample Data
- `POST /create-sample-data` - Create sample course and instructor

## Default Users

After creating sample data, you can use these credentials:

**Instructor:**
- Email: `instructor@example.com`
- Password: `password123`
- Role: Instructor

**Student:**
- Email: `student@example.com`
- Password: `password123`
- Role: Student

## Access Points

- **Frontend Application**: http://localhost:3000
- **Backend API**: http://localhost:5000

## Usage

1. **Create Sample Data**
   ```bash
   curl -X POST http://localhost:5000/create-sample-data
   ```

2. **Browse Courses**
   - Visit http://localhost:3000
   - Browse available courses without login

3. **User Registration**
   - Click "Sign Up"
   - Fill registration form
   - Choose role (Student or Instructor)

4. **Login**
   - Use credentials to login
   - Access dashboard and enrolled courses

5. **Course Enrollment**
   - Browse courses
   - Click "View Course" for details
   - Click "Enroll Now" to enroll

6. **Learning**
   - Access enrolled courses from dashboard
   - Watch YouTube videos
   - Track progress
   - Navigate between lessons

## Features in Detail

### Course Structure
- **Courses** contain multiple **Sections**
- **Sections** contain multiple **Lessons**
- **Lessons** contain YouTube video URLs

### Progress Tracking
- Automatic progress calculation
- Lesson completion status
- Course completion percentage
- Last watched lesson tracking

### YouTube Integration
- Embed YouTube videos using iframe
- Support for various YouTube URL formats
- No video file storage required

### Responsive Design
- Mobile-friendly interface
- Tablet and desktop optimized
- Adaptive layout for different screen sizes

## Development

### Adding New Features
1. Backend: Add routes in `app.py`
2. Frontend: Create components in `src/components/`
3. Services: Add API calls in `src/services/`

### Database Changes
1. Update `models.py` for new models
2. Modify `database.sql` for schema changes
3. Run migration scripts as needed

## Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

## License

This project is open source and available under the MIT License.
