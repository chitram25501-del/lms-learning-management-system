import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { courseService } from '../services/courseService';
import './LearningPage.css';

const LearningPage = () => {
  const { courseId } = useParams();
  const [lessons, setLessons] = useState([]);
  const [currentLesson, setCurrentLesson] = useState(null);
  const [loading, setLoading] = useState(true);
  const [progress, setProgress] = useState(0);

  useEffect(() => {
    fetchLessons();
    fetchProgress();
  }, [courseId]);

  const fetchLessons = async () => {
    try {
      const lessonsData = await courseService.getCourseLessons(courseId);
      setLessons(lessonsData);
      if (lessonsData.length > 0) {
        handleLessonSelect(lessonsData[0]);
      }
    } catch (error) {
      console.error('Error fetching lessons:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchProgress = async () => {
    try {
      const progressData = await courseService.getProgress(courseId);
      setProgress(progressData.progress_percentage);
    } catch (error) {
      console.error('Error fetching progress:', error);
    }
  };

  const handleLessonSelect = async (lesson) => {
    try {
      const lessonData = await courseService.getLesson(lesson.lesson_id);
      setCurrentLesson(lessonData);
      
      // Track that this lesson was watched
      await courseService.updateProgress(lesson.lesson_id, 'in_progress');
    } catch (error) {
      console.error('Error fetching lesson:', error);
    }
  };

  const handleLessonComplete = async () => {
    if (currentLesson) {
      try {
        await courseService.updateProgress(currentLesson.lesson_id);
        await fetchProgress();
        
        // Mark lesson as completed in the list
        setLessons(prev => 
          prev.map(lesson => 
            lesson.lesson_id === currentLesson.lesson_id 
              ? { ...lesson, completed: true }
              : lesson
          )
        );
      } catch (error) {
        console.error('Error updating progress:', error);
      }
    }
  };

  const getCurrentIndex = () => {
    if (!currentLesson) return -1;
    return lessons.findIndex(lesson => lesson.lesson_id === currentLesson.lesson_id);
  };

  const handleNext = () => {
    const currentIndex = getCurrentIndex();
    if (currentIndex < lessons.length - 1) {
      handleLessonSelect(lessons[currentIndex + 1]);
    }
  };

  const handlePrevious = () => {
    const currentIndex = getCurrentIndex();
    if (currentIndex > 0) {
      handleLessonSelect(lessons[currentIndex - 1]);
    }
  };

  if (loading) {
    return <div className="loading">Loading course content...</div>;
  }

  return (
    <div className="learning-page">
      <div className="learning-container">
        <div className="video-section">
          {currentLesson && (
            <div className="video-container">
              <div className="video-wrapper">
                <iframe
                  src={currentLesson.youtube_embed_url + '?rel=0&modestbranding=1&autohide=1&showinfo=0&controls=1'}
                  title={currentLesson.title}
                  frameBorder="0"
                  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                  allowFullScreen
                  className="video-player"
                />
              </div>
              <div className="lesson-info">
                <div className="lesson-header">
                  <h2>{currentLesson.title}</h2>
                  <div className="lesson-meta">
                    <span className="duration-badge">⏱️ {currentLesson.duration} minutes</span>
                    <span className="video-badge">📹 YouTube Video</span>
                  </div>
                </div>
                
                <div className="progress-section">
                  <div className="progress-header">
                    <span>Course Progress</span>
                    <span>{Math.round(progress)}% Complete</span>
                  </div>
                  <div className="progress-bar">
                    <div 
                      className="progress-fill" 
                      style={{ width: `${progress}%` }}
                    />
                  </div>
                </div>
                
                <div className="lesson-controls">
                  <button 
                    onClick={handlePrevious} 
                    disabled={getCurrentIndex() <= 0}
                    className="btn btn-secondary"
                  >
                    ← Previous
                  </button>
                  <button 
                    onClick={handleLessonComplete}
                    className="btn btn-success"
                  >
                    ✓ Mark Complete
                  </button>
                  <button 
                    onClick={handleNext} 
                    disabled={getCurrentIndex() >= lessons.length - 1}
                    className="btn btn-secondary"
                  >
                    Next →
                  </button>
                </div>
                
                <div className="video-tips">
                  <h4>💡 Video Tips:</h4>
                  <ul>
                    <li>Use the fullscreen button for better viewing experience</li>
                    <li>Adjust video quality using the settings gear icon</li>
                    <li>Use the spacebar to pause/play the video</li>
                    <li>Turn on captions (CC) if available</li>
                  </ul>
                </div>
              </div>
            </div>
          )}
        </div>
        
        <div className="lessons-sidebar">
          <div className="sidebar-header">
            <h3>Course Content</h3>
            <Link to="/dashboard" className="back-to-dashboard">← Dashboard</Link>
          </div>
          <div className="lessons-list">
            {lessons.map((lesson, index) => (
              <div
                key={lesson.lesson_id}
                className={`lesson-item ${currentLesson?.lesson_id === lesson.lesson_id ? 'active' : ''} ${lesson.completed ? 'completed' : ''}`}
                onClick={() => handleLessonSelect(lesson)}
              >
                <div className="lesson-number">{index + 1}</div>
                <div className="lesson-details">
                  <div className="lesson-title">{lesson.title}</div>
                  <div className="lesson-meta">
                    <span className="duration">{lesson.duration} min</span>
                    {lesson.completed && <span className="completed-badge">✓</span>}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default LearningPage;
