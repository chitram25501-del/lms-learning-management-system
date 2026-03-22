from flask import Flask, request, jsonify
from flask_cors import CORS
from models import db, User, Course, Section, Lesson, Enrollment, Progress
from config_sqlite import Config
import jwt
import datetime
from functools import wraps

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
CORS(app)

# JWT Token decorator
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            token = request.headers['Authorization'].split(" ")[1]
        
        if not token:
            return jsonify({'message': 'Token is missing!'}), 401
        
        try:
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            current_user = User.query.get(data['user_id'])
            if not current_user:
                return jsonify({'message': 'User not found!'}), 401
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token has expired!'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Token is invalid!'}), 401
        
        return f(current_user, *args, **kwargs)
    
    return decorated

# Authentication Routes
@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already exists!'}), 400
    
    user = User(
        name=data['name'],
        email=data['email'],
        role=data.get('role', 'student')
    )
    user.set_password(data['password'])
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'message': 'User created successfully!'}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    
    if user and user.check_password(data['password']):
        token = jwt.encode({
            'user_id': user.user_id,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        }, app.config['SECRET_KEY'])
        
        return jsonify({
            'token': token,
            'user': {
                'user_id': user.user_id,
                'name': user.name,
                'email': user.email,
                'role': user.role
            }
        })
    
    return jsonify({'message': 'Invalid credentials!'}), 401

@app.route('/verify-token', methods=['GET'])
@token_required
def verify_token(current_user):
    return jsonify({
        'user_id': current_user.user_id,
        'name': current_user.name,
        'email': current_user.email,
        'role': current_user.role
    })

# Course Routes
@app.route('/courses', methods=['GET'])
def get_courses():
    courses = Course.query.all()
    result = []
    
    for course in courses:
        result.append({
            'course_id': course.course_id,
            'title': course.title,
            'description': course.description,
            'thumbnail': course.thumbnail,
            'category': course.category,
            'instructor': course.instructor.name if course.instructor else 'Unknown',
            'total_lessons': course.total_lessons,
            'total_duration': course.total_duration
        })
    
    return jsonify(result)

@app.route('/courses/<int:course_id>', methods=['GET'])
def get_course_details(course_id):
    course = Course.query.get_or_404(course_id)
    
    # Get sections and lessons
    sections_data = []
    for section in course.sections:
        lessons_data = []
        for lesson in section.lessons:
            lessons_data.append({
                'lesson_id': lesson.lesson_id,
                'title': lesson.title,
                'order_number': lesson.order_number,
                'duration': lesson.duration
            })
        
        sections_data.append({
            'section_id': section.section_id,
            'title': section.title,
            'order_number': section.order_number,
            'lessons': lessons_data
        })
    
    return jsonify({
        'course_id': course.course_id,
        'title': course.title,
        'description': course.description,
        'thumbnail': course.thumbnail,
        'category': course.category,
        'instructor': course.instructor.name if course.instructor else 'Unknown',
        'total_lessons': course.total_lessons,
        'total_duration': course.total_duration,
        'sections': sections_data
    })

@app.route('/courses/<int:course_id>/lessons', methods=['GET'])
@token_required
def get_course_lessons(current_user, course_id):
    course = Course.query.get_or_404(course_id)
    
    # Check if user is enrolled
    enrollment = Enrollment.query.filter_by(
        user_id=current_user.user_id,
        course_id=course_id
    ).first()
    
    if not enrollment:
        return jsonify({'message': 'Not enrolled in this course!'}), 403
    
    lessons_data = []
    for section in course.sections:
        for lesson in section.lessons:
            # Check progress
            progress = Progress.query.filter_by(
                user_id=current_user.user_id,
                lesson_id=lesson.lesson_id
            ).first()
            
            lessons_data.append({
                'lesson_id': lesson.lesson_id,
                'section_id': section.section_id,
                'section_title': section.title,
                'title': lesson.title,
                'order_number': lesson.order_number,
                'duration': lesson.duration,
                'completed': progress.status == 'completed' if progress else False
            })
    
    return jsonify(lessons_data)

@app.route('/lesson/<int:lesson_id>', methods=['GET'])
@token_required
def get_lesson(current_user, lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    
    # Check enrollment
    enrollment = Enrollment.query.filter_by(
        user_id=current_user.user_id,
        course_id=lesson.section.course_id
    ).first()
    
    if not enrollment:
        return jsonify({'message': 'Not enrolled in this course!'}), 403
    
    # Extract YouTube video ID with better URL handling
    youtube_url = lesson.youtube_url
    video_id = None
    
    # Handle various YouTube URL formats
    if 'youtube.com/watch?v=' in youtube_url:
        video_id = youtube_url.split('v=')[1].split('&')[0]
    elif 'youtu.be/' in youtube_url:
        video_id = youtube_url.split('youtu.be/')[1].split('?')[0]
    elif 'youtube.com/embed/' in youtube_url:
        video_id = youtube_url.split('embed/')[1].split('?')[0]
    elif 'youtube.com/shorts/' in youtube_url:
        video_id = youtube_url.split('shorts/')[1].split('?')[0]
    else:
        # Fallback: try to extract from any format
        video_id = youtube_url.split('/')[-1].split('?')[0]
    
    if not video_id:
        return jsonify({'message': 'Invalid YouTube URL!'}), 400
    
    # Create embed URL with parameters for better player experience
    embed_params = {
        'rel': '0',
        'modestbranding': '1', 
        'autohide': '1',
        'showinfo': '0',
        'controls': '1',
        'fs': '1',
        'cc_load_policy': '1',
        'hl': 'en'
    }
    
    embed_url = f"https://www.youtube.com/embed/{video_id}?" + "&".join([f"{k}={v}" for k, v in embed_params.items()])
    
    return jsonify({
        'lesson_id': lesson.lesson_id,
        'title': lesson.title,
        'youtube_embed_url': embed_url,
        'youtube_video_id': video_id,
        'duration': lesson.duration
    })

# Enrollment Routes
@app.route('/enroll', methods=['POST'])
@token_required
def enroll_course(current_user):
    data = request.get_json()
    course_id = data['course_id']
    
    # Check if course exists
    course = Course.query.get_or_404(course_id)
    
    # Check if already enrolled
    existing_enrollment = Enrollment.query.filter_by(
        user_id=current_user.user_id,
        course_id=course_id
    ).first()
    
    if existing_enrollment:
        return jsonify({'message': 'Already enrolled!'}), 400
    
    enrollment = Enrollment(
        user_id=current_user.user_id,
        course_id=course_id
    )
    
    db.session.add(enrollment)
    db.session.commit()
    
    return jsonify({'message': 'Enrolled successfully!'})

@app.route('/enrollments', methods=['GET'])
@token_required
def get_user_enrollments(current_user):
    enrollments = Enrollment.query.filter_by(user_id=current_user.user_id).all()
    result = []
    
    for enrollment in enrollments:
        course = enrollment.course
        # Get progress
        completed_lessons = Progress.query.filter_by(
            user_id=current_user.user_id,
            course_id=course.course_id,
            status='completed'
        ).count()
        
        progress_percentage = (completed_lessons / course.total_lessons) * 100 if course.total_lessons > 0 else 0
        
        result.append({
            'course_id': course.course_id,
            'title': course.title,
            'description': course.description,
            'thumbnail': course.thumbnail,
            'instructor': course.instructor.name if course.instructor else 'Unknown',
            'enrollment_date': enrollment.enrollment_date.isoformat(),
            'completed_lessons': completed_lessons,
            'total_lessons': course.total_lessons,
            'progress_percentage': round(progress_percentage, 2)
        })
    
    return jsonify(result)

# Progress Routes
@app.route('/progress/update', methods=['POST'])
@token_required
def update_progress(current_user):
    data = request.get_json()
    lesson_id = data['lesson_id']
    status = data.get('status', 'completed')
    
    lesson = Lesson.query.get_or_404(lesson_id)
    
    # Check enrollment
    enrollment = Enrollment.query.filter_by(
        user_id=current_user.user_id,
        course_id=lesson.section.course_id
    ).first()
    
    if not enrollment:
        return jsonify({'message': 'Not enrolled in this course!'}), 403
    
    # Update or create progress
    progress = Progress.query.filter_by(
        user_id=current_user.user_id,
        lesson_id=lesson_id
    ).first()
    
    if progress:
        progress.status = status
        progress.last_watched = datetime.datetime.utcnow()
    else:
        progress = Progress(
            user_id=current_user.user_id,
            course_id=lesson.section.course_id,
            lesson_id=lesson_id,
            status=status
        )
        db.session.add(progress)
    
    db.session.commit()
    
    return jsonify({'message': 'Progress updated!'})

@app.route('/progress/<int:course_id>', methods=['GET'])
@token_required
def get_course_progress(current_user, course_id):
    # Check enrollment
    enrollment = Enrollment.query.filter_by(
        user_id=current_user.user_id,
        course_id=course_id
    ).first()
    
    if not enrollment:
        return jsonify({'message': 'Not enrolled in this course!'}), 403
    
    course = Course.query.get_or_404(course_id)
    
    # Get completed lessons count
    completed_lessons = Progress.query.filter_by(
        user_id=current_user.user_id,
        course_id=course_id,
        status='completed'
    ).count()
    
    progress_percentage = (completed_lessons / course.total_lessons) * 100 if course.total_lessons > 0 else 0
    
    return jsonify({
        'completed_lessons': completed_lessons,
        'total_lessons': course.total_lessons,
        'progress_percentage': round(progress_percentage, 2)
    })

# Create sample data
@app.route('/create-sample-data', methods=['POST'])
def create_sample_data():
    # Create instructor user
    instructor = User.query.filter_by(email='instructor@example.com').first()
    if not instructor:
        instructor = User(
            name='John Instructor',
            email='instructor@example.com',
            role='instructor'
        )
        instructor.set_password('password123')
        db.session.add(instructor)
        db.session.commit()
    
    # Create sample course
    course = Course.query.filter_by(title='Introduction to React').first()
    if not course:
        course = Course(
            title='Introduction to React',
            description='Learn the basics of React.js including components, state, and props.',
            thumbnail='https://via.placeholder.com/300x200',
            category='Programming',
            instructor_id=instructor.user_id,
            total_lessons=5,
            total_duration=120
        )
        db.session.add(course)
        db.session.commit()
        
        # Create sections
        section1 = Section(
            course_id=course.course_id,
            title='Getting Started',
            order_number=1
        )
        section2 = Section(
            course_id=course.course_id,
            title='Components',
            order_number=2
        )
        db.session.add(section1)
        db.session.add(section2)
        db.session.commit()
        
        # Create lessons
        lessons = [
            Lesson(section_id=section1.section_id, title='Course Introduction', order_number=1, youtube_url='https://www.youtube.com/watch?v=Ke90Tje7VS0', duration=15),
            Lesson(section_id=section1.section_id, title='Setting Up Environment', order_number=2, youtube_url='https://www.youtube.com/watch?v=Ke90Tje7VS0', duration=20),
            Lesson(section_id=section2.section_id, title='Understanding Components', order_number=1, youtube_url='https://www.youtube.com/watch?v=Ke90Tje7VS0', duration=25),
            Lesson(section_id=section2.section_id, title='Creating Components', order_number=2, youtube_url='https://www.youtube.com/watch?v=Ke90Tje7VS0', duration=30),
            Lesson(section_id=section2.section_id, title='State and Props', order_number=3, youtube_url='https://www.youtube.com/watch?v=Ke90Tje7VS0', duration=30),
        ]
        
        for lesson in lessons:
            db.session.add(lesson)
        
        db.session.commit()
    
    return jsonify({'message': 'Sample data created successfully!'})

# Create course with sections and lessons
@app.route('/create-course', methods=['POST'])
def create_course():
    data = request.get_json()
    
    # Find or create instructor
    instructor = User.query.filter_by(email=data['instructor_email']).first()
    if not instructor:
        return jsonify({'message': 'Instructor not found!'}), 404
    
    # Calculate total lessons and duration
    total_lessons = sum(len(section['lessons']) for section in data['sections'])
    total_duration = sum(
        lesson['duration'] 
        for section in data['sections'] 
        for lesson in section['lessons']
    )
    
    # Create course
    course = Course(
        title=data['title'],
        description=data['description'],
        thumbnail=data['thumbnail'],
        category=data['category'],
        instructor_id=instructor.user_id,
        total_lessons=total_lessons,
        total_duration=total_duration
    )
    db.session.add(course)
    db.session.commit()
    
    # Create sections and lessons
    for section_data in data['sections']:
        section = Section(
            course_id=course.course_id,
            title=section_data['title'],
            order_number=section_data.get('order_number', 1)
        )
        db.session.add(section)
        db.session.commit()
        
        for lesson_data in section_data['lessons']:
            lesson = Lesson(
                section_id=section.section_id,
                title=lesson_data['title'],
                order_number=lesson_data.get('order_number', 1),
                youtube_url=lesson_data['youtube_url'],
                duration=lesson_data['duration']
            )
            db.session.add(lesson)
    
    db.session.commit()
    
    return jsonify({
        'message': 'Course created successfully!',
        'course_id': course.course_id,
        'title': course.title,
        'total_lessons': total_lessons,
        'total_duration': total_duration
    })

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
