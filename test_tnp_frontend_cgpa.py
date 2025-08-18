"""
Test TNP Frontend CGPA Calculation Logic
"""

from tnp_logic import TNPLogic

def test_tnp_logic():
    """Test the new TNP logic with sample data"""
    
    tnp = TNPLogic()
    
    # Test regulation detection
    print("=== Regulation Detection ===")
    test_ids = ['23B81A1201', '20B81A0001', '19B81A0001', '16B81A0001']
    for student_id in test_ids:
        regulation = tnp.detect_regulation(student_id)
        print(f"Student ID: {student_id} -> Regulation: {regulation}")
    
    # Test grade point mappings
    print("\n=== Grade Point Mappings ===")
    for regulation in ['R16', 'R19', 'R20', 'R23']:
        grade_map = tnp.get_grade_points_map(regulation)
        print(f"{regulation}: {grade_map}")
    
    # Test sample student data with subjects
    print("\n=== Sample Student Processing ===")
    sample_student = {
        'student_id': '23B81A1201',
        'name': 'Test Student',
        'subjectGrades': [
            {'code': 'CS101', 'subject': 'Programming', 'grade': 'S', 'credits': 4},
            {'code': 'CS102', 'subject': 'Data Structures', 'grade': 'A', 'credits': 4},
            {'code': 'CS103', 'subject': 'Mathematics', 'grade': 'B', 'credits': 3},
            {'code': 'CS104', 'subject': 'Physics', 'grade': 'C', 'credits': 3},
            {'code': 'CS105', 'subject': 'English', 'grade': 'D', 'credits': 2},
            # Duplicate subject with better grade (supply exam improvement)
            {'code': 'CS105', 'subject': 'English', 'grade': 'B', 'credits': 2},
            {'code': 'CS106', 'subject': 'Failed Subject', 'grade': 'F', 'credits': 3}
        ]
    }
    
    result = tnp.process_student_data(sample_student)
    
    print(f"Student ID: {result['student_id']}")
    print(f"Regulation: {result['regulation']}")
    print(f"Branch: {result['branch']}")
    print(f"CGPA: {result['cgpa']}")
    print(f"Backlogs: {result['backlogs']}")
    print(f"Eligible: {result['eligible']}")
    print(f"Total Subjects: {result['total_subjects']}")
    print(f"Supply Improvements: {result['supply_improvements']}")
    print(f"Calculation Method: {result['calculation_method']}")
    
    # Test CGPA to percentage conversion
    percentage = tnp.convert_cgpa_to_percentage(result['cgpa'], result['regulation'])
    print(f"Percentage: {percentage}%")
    
    # Test class award
    class_award = tnp.get_class_award(result['cgpa'], result['regulation'], result['backlogs'] > 0)
    print(f"Class Award: {class_award}")
    
    # Test consolidation logic
    print("\n=== Subject Consolidation Test ===")
    all_subjects = sample_student['subjectGrades']
    consolidated = tnp.consolidate_subjects_best_grade(all_subjects, result['regulation'])
    
    print(f"Original subjects: {len(all_subjects)}")
    print(f"After consolidation: {len(consolidated)}")
    
    for subject in consolidated:
        improved_mark = " (✓ Improved)" if subject.get('improved', False) else ""
        print(f"  {subject['code']}: {subject['grade']} ({subject['credits']} credits){improved_mark}")
    
    # Test different regulations
    print("\n=== Different Regulation Tests ===")
    
    # R20 student
    r20_student = {
        'student_id': '20B81A1001', 
        'subjectGrades': [
            {'code': 'CS101', 'grade': 'A+', 'credits': 4},  # R20 uses A+
            {'code': 'CS102', 'grade': 'A', 'credits': 4},
            {'code': 'CS103', 'grade': 'B', 'credits': 3}
        ]
    }
    
    r20_result = tnp.process_student_data(r20_student)
    print(f"R20 Student - CGPA: {r20_result['cgpa']}, Regulation: {r20_result['regulation']}")
    
    # R16 student
    r16_student = {
        'student_id': '16B81A1001',
        'subjectGrades': [
            {'code': 'CS101', 'grade': 'O', 'credits': 4},  # R16 uses O
            {'code': 'CS102', 'grade': 'S', 'credits': 4},
            {'code': 'CS103', 'grade': 'A', 'credits': 3}
        ]
    }
    
    r16_result = tnp.process_student_data(r16_student)
    print(f"R16 Student - CGPA: {r16_result['cgpa']}, Regulation: {r16_result['regulation']}")

if __name__ == "__main__":
    test_tnp_logic()
