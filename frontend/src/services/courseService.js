import api from './authService';

export const courseService = {
  getAllCourses: async () => {
    const response = await api.get('/courses');
    return response.data;
  },

  getCourseDetails: async (courseId) => {
    const response = await api.get(`/courses/${courseId}`);
    return response.data;
  },

  getCourseLessons: async (courseId) => {
    const response = await api.get(`/courses/${courseId}/lessons`);
    return response.data;
  },

  getLesson: async (lessonId) => {
    const response = await api.get(`/lesson/${lessonId}`);
    return response.data;
  },

  enrollCourse: async (courseId) => {
    const response = await api.post('/enroll', { course_id: courseId });
    return response.data;
  },

  getEnrollments: async () => {
    const response = await api.get('/enrollments');
    return response.data;
  },

  getProgress: async (courseId) => {
    const response = await api.get(`/progress/${courseId}`);
    return response.data;
  },

  updateProgress: async (lessonId, status = 'completed') => {
    const response = await api.post('/progress/update', { lesson_id: lessonId, status });
    return response.data;
  }
};
