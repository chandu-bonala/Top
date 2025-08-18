"""
Check Firebase database for actual credit values
"""
import firebase_admin
from firebase_admin import credentials, firestore
import json

# Initialize Firebase if not already done
if not firebase_admin._apps:
    cred = credentials.Certificate('serviceAccount.json')
    firebase_admin.initialize_app(cred)

db = firestore.client()

def check_credits_in_database():
    """Check what credit values are actually stored in database"""
    
    # Get a sample student
    students_ref = db.collection('students')
    sample_docs = students_ref.limit(1).get()
    
    if not sample_docs:
        print("No students found in database")
        return
    
    student_doc = sample_docs[0]
    student_data = student_doc.to_dict()
    
    print(f"\nChecking student: {student_doc.id}")
    print("="*50)
    
    # Check all semesters
    for sem_num in range(1, 9):
        sem_key = f'semester_{sem_num}'
        if sem_key in student_data:
            subjects = student_data[sem_key]
            print(f"\n{sem_key.upper()}:")
            
            for i, subject in enumerate(subjects):
                code = subject.get('code', 'N/A')
                name = subject.get('subject', 'N/A')[:30]
                credits = subject.get('credits', 'MISSING')
                grade = subject.get('grade', 'N/A')
                
                print(f"  {i+1:2d}. {code:12s} | {credits:>8s} | {grade:>5s} | {name}")
            
            # Count subjects with and without credits
            with_credits = sum(1 for s in subjects if 'credits' in s)
            total_subjects = len(subjects)
            print(f"     → Subjects with credits: {with_credits}/{total_subjects}")
    
    return student_data

if __name__ == "__main__":
    check_credits_in_database()
