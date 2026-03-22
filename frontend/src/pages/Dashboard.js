import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { courseService } from '../services/courseService';
import './Dashboard.css';

const Dashboard = () => {
  const { user, logout } = useAuth();
  const [enrollments, setEnrollments] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchEnrollments();
  }, []);

  const fetchEnrollments = async () => {
    try {
      const enrollmentsData = await courseService.getEnrollments();
      setEnrollments(enrollmentsData);
    } catch (error) {
      console.error('Error fetching enrollments:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading dashboard...</div>;
  }

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1>Welcome back, {user?.name}!</h1>
        <div className="user-info">
          <span>{user?.email}</span>
          <button onClick={logout} className="btn btn-secondary logout-btn">
            Logout
          </button>
        </div>
      </div>

      <div className="dashboard-content">
        <div className="stats-section">
          <h2>Your Learning Progress</h2>
          <div className="stats-grid">
            <div className="stat-card">
              <div className="stat-number">{enrollments.length}</div>
              <div className="stat-label">Enrolled Courses</div>
            </div>
            <div className="stat-card">
              <div className="stat-number">
                {enrollments.reduce((acc, enrollment) => acc + enrollment.completed_lessons, 0)}
              </div>
              <div className="stat-label">Completed Lessons</div>
            </div>
            <div className="stat-card">
              <div className="stat-number">
                {enrollments.reduce((acc, enrollment) => acc + enrollment.total_lessons, 0)}
              </div>
              <div className="stat-label">Total Lessons</div>
            </div>
          </div>
        </div>

        <div className="courses-section">
          <div className="section-header">
            <h2>My Courses</h2>
            <Link to="/courses" className="btn btn-primary">
              Browse Courses
            </Link>
          </div>
          
          {enrollments.length === 0 ? (
            <div className="empty-state">
              <h3>No courses enrolled yet</h3>
              <p>Start your learning journey by browsing our course catalog.</p>
              <Link to="/courses" className="btn btn-primary">
                Browse Courses
              </Link>
            </div>
          ) : (
            <div className="enrolled-courses">
              {enrollments.map(enrollment => (
                <div key={enrollment.course_id} className="enrollment-card">
                  <img 
                    src={enrollment.thumbnail || 'https://via.placeholder.com/300x200'} 
                    alt={enrollment.title}
                    className="course-thumbnail"
                  />
                  <div className="course-info">
                    <h3>{enrollment.title}</h3>
                    <p className="instructor">By {enrollment.instructor}</p>
                    <div className="progress-info">
                      <div className="progress-bar">
                        <div 
                          className="progress-fill" 
                          style={{ width: `${enrollment.progress_percentage}%` }}
                        />
                      </div>
                      <span className="progress-text">
                        {enrollment.completed_lessons}/{enrollment.total_lessons} lessons completed
                      </span>
                    </div>
                    <div className="course-actions">
                      <Link 
                        to={`/learn/${enrollment.course_id}`} 
                        className="btn btn-primary"
                      >
                        Continue Learning
                      </Link>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
