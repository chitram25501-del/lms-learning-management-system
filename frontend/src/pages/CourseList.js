import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { courseService } from '../services/courseService';
import './CourseList.css';

const CourseList = () => {
  const [courses, setCourses] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchCourses();
  }, []);

  const fetchCourses = async () => {
    try {
      const coursesData = await courseService.getAllCourses();
      setCourses(coursesData);
    } catch (error) {
      console.error('Error fetching courses:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading courses...</div>;
  }

  return (
    <div className="course-list">
      <h1>Available Courses</h1>
      <div className="courses-grid">
        {courses.map(course => (
          <div key={course.course_id} className="course-card">
            <div className="course-thumbnail-container">
              <img 
                src={course.thumbnail || 'https://via.placeholder.com/300x200'} 
                alt={course.title}
                className="course-thumbnail"
              />
              <div className="course-overlay">
                <span className="video-indicator">📹 {course.total_lessons} Videos</span>
              </div>
            </div>
            <div className="course-info">
              <h3>{course.title}</h3>
              <p className="instructor">By {course.instructor}</p>
              <p className="description">{course.description}</p>
              <div className="course-meta">
                <span className="lessons">📚 {course.total_lessons} lessons</span>
                <span className="duration">⏱️ {course.total_duration} min</span>
              </div>
              <div className="course-tags">
                <span className="category-tag">{course.category}</span>
                <span className="youtube-tag">YouTube Integrated</span>
              </div>
              <Link to={`/courses/${course.course_id}`} className="btn btn-primary">
                View Course
              </Link>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default CourseList;
