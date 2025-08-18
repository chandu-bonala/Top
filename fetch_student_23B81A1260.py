#!/usr/bin/env python3
"""
Fetch actual data for student 23B81A1260 from Firebase
"""

import os
import firebase_admin
from firebase_admin import credentials, firestore
from tnp_logic import TNPLogic

def fetch_student_data():
    """Fetch student 23B81A1260 from Firebase"""
    
    # Initialize Firebase if not already done
    if not firebase_admin._apps:
        if os.path.exists('serviceAccount.json'):
            cred = credentials.Certificate('serviceAccount.json')
            firebase_admin.initialize_app(cred)
    
    db = firestore.client()
    
    # Query for the specific student
    student_id = "23B81A1260"
    
    print(f"=== Fetching data for student {student_id} ===")
    
    # Try different collections
    collections_to_check = [
        'students',
        'student_results', 
        'results',
        'studentResults',
        'autonomous_results',
        'jntuk_results'
    ]
    
    student_data = None
    
    for collection_name in collections_to_check:
        try:
            print(f"\nChecking collection: {collection_name}")
            docs = db.collection(collection_name).where('student_id', '==', student_id).limit(1).get()
            
            if docs:
                student_data = docs[0].to_dict()
                print(f"Found student data in {collection_name}")
                break
            else:
                # Try with register_number field
                docs = db.collection(collection_name).where('register_number', '==', student_id).limit(1).get()
                if docs:
                    student_data = docs[0].to_dict()
                    print(f"Found student data in {collection_name} (register_number field)")
                    break
                print(f"No data found in {collection_name}")
        except Exception as e:
            print(f"Error checking {collection_name}: {e}")
    
    if student_data:
        print(f"\n=== Student Data Found ===")
        print(f"Student ID: {student_data.get('student_id', 'N/A')}")
        print(f"Name: {student_data.get('name', 'N/A')}")
        print(f"Regulation: {student_data.get('regulation', 'N/A')}")
        
        # Check for subjects in different fields
        subject_fields = ['subjects', 'subjectGrades', 'semesters', 'grades']
        
        for field in subject_fields:
            if field in student_data:
                print(f"\nFound subjects in field: {field}")
                subjects = student_data[field]
                
                if isinstance(subjects, list):
                    print(f"Number of subjects: {len(subjects)}")
                    if len(subjects) > 0:
                        print("First few subjects:")
                        for i, subject in enumerate(subjects[:5]):
                            print(f"  {i+1}. {subject}")
                elif isinstance(subjects, dict):
                    print(f"Semester-wise data with {len(subjects)} semesters")
                    for sem, sem_data in subjects.items():
                        if isinstance(sem_data, dict) and 'subjects' in sem_data:
                            print(f"  Semester {sem}: {len(sem_data['subjects'])} subjects")
        
        # Calculate CGPA using TNP logic
        tnp = TNPLogic()
        result = tnp.process_student_data(student_data)
        
        print(f"\n=== TNP Calculation Results ===")
        print(f"CGPA: {result['cgpa']}")
        print(f"Backlogs: {result['backlogs']}")
        print(f"Percentage: {result.get('percentage', 'N/A')}")
        print(f"Eligible: {result['eligible']}")
        print(f"Total Subjects: {result['total_subjects']}")
        print(f"Calculation Method: {result['calculation_method']}")
        
        if 'detailed_info' in result:
            detailed = result['detailed_info']
            if 'semester_sgpas' in detailed:
                print(f"\nSemester Breakdown:")
                for sem_data in detailed['semester_sgpas']:
                    print(f"Semester {sem_data['semester']}: SGPA = {sem_data['sgpa']}, Credits = {sem_data['credits']}")
        
    else:
        print(f"\nNo data found for student {student_id} in any collection")
        
        # List available students for debugging
        try:
            print(f"\nListing first 5 students from 'students' collection:")
            docs = db.collection('students').limit(5).get()
            for doc in docs:
                data = doc.to_dict()
                print(f"  {data.get('student_id', 'No ID')} - {data.get('name', 'No name')}")
        except Exception as e:
            print(f"Error listing students: {e}")

if __name__ == "__main__":
    fetch_student_data()
