import requests
import json

def create_additional_courses():
    """Create additional courses with real YouTube videos"""
    
    courses_data = [
        {
            "title": "JavaScript Fundamentals",
            "description": "Master the fundamentals of JavaScript programming including variables, functions, arrays, and objects. Perfect for beginners who want to start their web development journey.",
            "thumbnail": "https://via.placeholder.com/300x200/FF6B6B/FFFFFF?text=JavaScript",
            "category": "Programming",
            "instructor_email": "instructor@example.com",
            "sections": [
                {
                    "title": "JavaScript Basics",
                    "lessons": [
                        {"title": "Introduction to JavaScript", "youtube_url": "https://www.youtube.com/watch?v=W6NZfCO5SIk", "duration": 15},
                        {"title": "Variables and Data Types", "youtube_url": "https://www.youtube.com/watch?v=PkZNo7MFNFg", "duration": 20},
                        {"title": "Operators and Expressions", "youtube_url": "https://www.youtube.com/watch?v=G3e-cpL8fbI", "duration": 18}
                    ]
                },
                {
                    "title": "Functions and Arrays",
                    "lessons": [
                        {"title": "Functions in JavaScript", "youtube_url": "https://www.youtube.com/watch?v=Nofap0sV8_o", "duration": 25},
                        {"title": "Working with Arrays", "youtube_url": "https://www.youtube.com/watch?v=R8rmzD_Dm_A", "duration": 22},
                        {"title": "Array Methods", "youtube_url": "https://www.youtube.com/watch?v=BSrfMm2m_nk", "duration": 20}
                    ]
                }
            ]
        },
        {
            "title": "Python for Data Science",
            "description": "Learn Python programming with a focus on data science applications. Cover NumPy, Pandas, and basic data visualization techniques.",
            "thumbnail": "https://via.placeholder.com/300x200/4ECDC4/FFFFFF?text=Python",
            "category": "Data Science",
            "instructor_email": "instructor@example.com",
            "sections": [
                {
                    "title": "Python Basics",
                    "lessons": [
                        {"title": "Python Installation and Setup", "youtube_url": "https://www.youtube.com/watch?v=YYXdXT2gi-U", "duration": 12},
                        {"title": "Variables and Data Types", "youtube_url": "https://www.youtube.com/watch?v=rfscVS0vtbw", "duration": 18},
                        {"title": "Control Flow", "youtube_url": "https://www.youtube.com/watch?v=DZwmZ8Usvnk", "duration": 20}
                    ]
                },
                {
                    "title": "Data Science Libraries",
                    "lessons": [
                        {"title": "Introduction to NumPy", "youtube_url": "https://www.youtube.com/watch?v=QUT1VHiLmmI", "duration": 25},
                        {"title": "Pandas Basics", "youtube_url": "https://www.youtube.com/watch?v=vmEHCJofslg", "duration": 30},
                        {"title": "Data Visualization with Matplotlib", "youtube_url": "https://www.youtube.com/watch?v=UO98lJQ3QGI", "duration": 28}
                    ]
                }
            ]
        },
        {
            "title": "Web Design with CSS",
            "description": "Master modern CSS techniques including Flexbox, Grid, animations, and responsive design. Create beautiful and responsive websites.",
            "thumbnail": "https://via.placeholder.com/300x200/FFD93D/000000?text=CSS",
            "category": "Web Development",
            "instructor_email": "instructor@example.com",
            "sections": [
                {
                    "title": "CSS Fundamentals",
                    "lessons": [
                        {"title": "CSS Introduction and Syntax", "youtube_url": "https://www.youtube.com/watch?v=yfoY53QXEnI", "duration": 15},
                        {"title": "Selectors and Specificity", "youtube_url": "https://www.youtube.com/watch?v=1Rs2ND1ryYc", "duration": 20},
                        {"title": "Box Model and Layout", "youtube_url": "https://www.youtube.com/watch?v=FEMQ3vQtZQ4", "duration": 18}
                    ]
                },
                {
                    "title": "Modern CSS Techniques",
                    "lessons": [
                        {"title": "Flexbox Layout", "youtube_url": "https://www.youtube.com/watch?v=3YW65K6iHYk", "duration": 25},
                        {"title": "CSS Grid", "youtube_url": "https://www.youtube.com/watch?v=EOvNbL2e9qM", "duration": 22},
                        {"title": "Responsive Design", "youtube_url": "https://www.youtube.com/watch?v=UR-IbDqV4wo", "duration": 20}
                    ]
                }
            ]
        },
        {
            "title": "Node.js Backend Development",
            "description": "Learn server-side JavaScript with Node.js. Build RESTful APIs, work with databases, and create scalable backend applications.",
            "thumbnail": "https://via.placeholder.com/300x200/6BCF7F/FFFFFF?text=Node.js",
            "category": "Backend Development",
            "instructor_email": "instructor@example.com",
            "sections": [
                {
                    "title": "Node.js Fundamentals",
                    "lessons": [
                        {"title": "Introduction to Node.js", "youtube_url": "https://www.youtube.com/watch?v=TlB_eWDSMt4", "duration": 18},
                        {"title": "Modules and Require", "youtube_url": "https://www.youtube.com/watch?v=x9r3Lh2KgyM", "duration": 15},
                        {"title": "File System Operations", "youtube_url": "https://www.youtube.com/watch?v=fBAvmEA8ozE", "duration": 20}
                    ]
                },
                {
                    "title": "Building APIs",
                    "lessons": [
                        {"title": "Express.js Framework", "youtube_url": "https://www.youtube.com/watch?v=L72fhGm1tfE", "duration": 25},
                        {"title": "RESTful API Design", "youtube_url": "https://www.youtube.com/watch?v=SLpUKAGnm-g", "duration": 22},
                        {"title": "Database Integration", "youtube_url": "https://www.youtube.com/watch?v=fgTGADljAeg", "duration": 28}
                    ]
                }
            ]
        },
        {
            "title": "Machine Learning Basics",
            "description": "Introduction to machine learning concepts and algorithms. Learn supervised and unsupervised learning with practical examples.",
            "thumbnail": "https://via.placeholder.com/300x200/FF6B9D/FFFFFF?text=ML",
            "category": "Artificial Intelligence",
            "instructor_email": "instructor@example.com",
            "sections": [
                {
                    "title": "ML Fundamentals",
                    "lessons": [
                        {"title": "What is Machine Learning?", "youtube_url": "https://www.youtube.com/watch?v=ukzFI9rgwfU", "duration": 20},
                        {"title": "Types of Machine Learning", "youtube_url": "https://www.youtube.com/watch?v=GwIo3gDZCVQ", "duration": 18},
                        {"title": "Training and Testing Data", "youtube_url": "https://www.youtube.com/watch?v=vF2_3f_9n2Q", "duration": 15}
                    ]
                },
                {
                    "title": "Common Algorithms",
                    "lessons": [
                        {"title": "Linear Regression", "youtube_url": "https://www.youtube.com/watch?v=nk2CQITm_eo", "duration": 25},
                        {"title": "Classification Algorithms", "youtube_url": "https://www.youtube.com/watch?v=4RGNVIwo8ZA", "duration": 22},
                        {"title": "Clustering with K-Means", "youtube_url": "https://www.youtube.com/watch?v=Xvwt7y2vjvw", "duration": 20}
                    ]
                }
            ]
        },
        {
            "title": "Digital Marketing Essentials",
            "description": "Learn digital marketing strategies including SEO, social media marketing, content marketing, and analytics to grow your online presence.",
            "thumbnail": "https://via.placeholder.com/300x200/95E1D3/000000?text=Marketing",
            "category": "Marketing",
            "instructor_email": "instructor@example.com",
            "sections": [
                {
                    "title": "Marketing Fundamentals",
                    "lessons": [
                        {"title": "Introduction to Digital Marketing", "youtube_url": "https://www.youtube.com/watch?v=dKzLJz0X_cE", "duration": 15},
                        {"title": "Understanding Your Audience", "youtube_url": "https://www.youtube.com/watch?v=8rVs5cHqN2c", "duration": 18},
                        {"title": "Marketing Funnel Basics", "youtube_url": "https://www.youtube.com/watch?v=KJBhZVvB3yM", "duration": 12}
                    ]
                },
                {
                    "title": "Marketing Channels",
                    "lessons": [
                        {"title": "Search Engine Optimization", "youtube_url": "https://www.youtube.com/watch?v=Ej5Cg-tA3cM", "duration": 25},
                        {"title": "Social Media Marketing", "youtube_url": "https://www.youtube.com/watch?v=M-Pc3gJgApM", "duration": 20},
                        {"title": "Email Marketing Strategies", "youtube_url": "https://www.youtube.com/watch?v=DGvYwJTGiAk", "duration": 18}
                    ]
                }
            ]
        }
    ]
    
    # Add each course
    for course_data in courses_data:
        print(f"Creating course: {course_data['title']}")
        
        # Create course
        course_response = requests.post('http://localhost:5000/create-course', json=course_data)
        if course_response.status_code == 200:
            print(f"[SUCCESS] Course '{course_data['title']}' created successfully")
        else:
            print(f"[ERROR] Failed to create course '{course_data['title']}'")
            print(course_response.text)

if __name__ == "__main__":
    create_additional_courses()
