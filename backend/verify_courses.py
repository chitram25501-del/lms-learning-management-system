import requests

def verify_courses():
    """Verify all courses and display their details"""
    
    try:
        response = requests.get('http://localhost:5000/courses')
        courses = response.json()
        
        print(f"Total courses available: {len(courses)}")
        print("\n" + "="*60)
        
        for i, course in enumerate(courses, 1):
            print(f"\n{i}. {course['title']}")
            print(f"   Category: {course['category']}")
            print(f"   Instructor: {course['instructor']}")
            print(f"   Total Lessons: {course['total_lessons']}")
            print(f"   Total Duration: {course['total_duration']} minutes")
            print(f"   Description: {course['description'][:100]}...")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    verify_courses()
