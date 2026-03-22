import React, { useState, useEffect } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { courseService } from '../services/courseService';
import './CourseDetails.css';

const CourseDetails = () => {
  const { id } = useParams();
  const { user } = useAuth();
  const navigate = useNavigate();
  const [course, setCourse] = useState(null);
  const [loading, setLoading] = useState(true);
  const [enrolling, setEnrolling] = useState(false);

  useEffect(() => {
    fetchCourseDetails();
  }, [id]);

  const fetchCourseDetails = async () => {
    try {
      const courseData = await courseService.getCourseDetails(id);
      setCourse(courseData);
    } catch (error) {
      console.error('Error fetching course details:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleEnroll = async () => {
    if (!user) {
      navigate('/login');
      return;
    }

    setEnrolling(true);
    try {
      await courseService.enrollCourse(id);
      navigate(`/learn/${id}`);
    } catch (error) {
      console.error('Error enrolling in course:', error);
    } finally {
      setEnrolling(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading course details...</div>;
  }

  if (!course) {
    return <div className="error">Course not found</div>;
  }

  return (
    <div className="course-details">
      <div className="course-header">
        <img 
          src={course.thumbnail || 'https://via.placeholder.com/800x400'} 
          alt={course.title}
          className="course-hero-image"
        />
        <div className="course-hero-content">
          <h1>{course.title}</h1>
          <p className="instructor">By {course.instructor}</p>
          <p className="category">{course.category}</p>
        </div>
      </div>

      <div className="course-content">
        <div className="course-main">
          <section className="course-description">
            <h2>About this course</h2>
            <p>{course.description}</p>
          </section>

          <section className="course-curriculum">
            <h2>Course Content</h2>
            <div className="curriculum-stats">
              <span>{course.sections?.length || 0} sections</span>
              <span>{course.total_lessons} lessons</span>
              <span>{course.total_duration} minutes</span>
            </div>
            <div className="sections-list">
              {course.sections?.map(section => (
                <div key={section.section_id} className="section-item">
                  <h3>{section.title}</h3>
                  <ul className="lessons-list">
                    {section.lessons.map(lesson => (
                      <li key={lesson.lesson_id}>
                        <span className="lesson-title">{lesson.title}</span>
                        <span className="lesson-duration">{lesson.duration} min</span>
                      </li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
          </section>
        </div>

        <div className="course-sidebar">
          <div className="enrollment-card">
            <div className="price">Free</div>
            <button 
              onClick={handleEnroll} 
              disabled={enrolling}
              className="btn btn-primary enroll-btn"
            >
              {enrolling ? 'Enrolling...' : 'Enroll Now'}
            </button>
            {!user && (
              <p className="login-prompt">
                <Link to="/login">Login</Link> to enroll in this course
              </p>
            )}
            <div className="course-features">
              <div className="feature">
                <span className="feature-icon">📚</span>
                <span>{course.total_lessons} lessons</span>
              </div>
              <div className="feature">
                <span className="feature-icon">⏱️</span>
                <span>{course.total_duration} minutes</span>
              </div>
              <div className="feature">
                <span className="feature-icon">🎓</span>
                <span>Certificate of completion</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CourseDetails;
