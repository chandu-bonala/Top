#!/usr/bin/env python3
"""
Test TNP CGPA calculation with user's exact data from images
Student: 23B81A1260 with actual subject data
"""

from tnp_logic import TNPLogic

def test_exact_student_data():
    """Test with exact data from user's images"""
    print("=== Testing TNP CGPA Calculation with Exact Student Data ===")
    
    tnp = TNPLogic()
    
    # Exact data from user's images for student 23B81A1260
    # Using R23 grade mapping: O/S=10, A=9, B=8, C=7, D=6, E=5, F=0
    
    student_subjects = [
        # From Image 1 (2nd Year data)
        {'subject': 'UNIVERSAL HUMAN VALUES', 'code': 'UHV1', 'credits': 3.0, 'grade': 'C', 'semester': '3'},
        {'subject': 'ENV SCI', 'code': 'ENV1', 'credits': 0.0, 'grade': 'COMPLETE', 'semester': '3'},  # Non-credit
        {'subject': 'DISCRETE MATHS', 'code': 'DM1', 'credits': 3.0, 'grade': 'C', 'semester': '3'},
        {'subject': 'DIGITAL LOGIC', 'code': 'DL1', 'credits': 3.0, 'grade': 'D', 'semester': '3'},
        {'subject': 'OOP JAVA (Theory)', 'code': 'OOP1', 'credits': 3.0, 'grade': 'A', 'semester': '3'},
        {'subject': 'OOP JAVA Lab', 'code': 'OOPLAB1', 'credits': 1.5, 'grade': 'S', 'semester': '3'},
        {'subject': 'PYTHON LAB', 'code': 'PYLAB1', 'credits': 2.0, 'grade': 'S', 'semester': '3'},
        {'subject': 'ADV DSA (Theory)', 'code': 'ADSA1', 'credits': 3.0, 'grade': 'D', 'semester': '3'},
        {'subject': 'ADV DSA Lab', 'code': 'ADSALAB1', 'credits': 1.5, 'grade': 'S', 'semester': '3'},
        
        # From Image 2 (1st Year data)
        {'subject': 'Diff Eqns & Vector Calc', 'code': 'DEVC1', 'credits': 3.0, 'grade': 'D', 'semester': '1'},
        {'subject': 'Data Structures', 'code': 'DS1', 'credits': 3.0, 'grade': 'B', 'semester': '1'},
        {'subject': 'Data Structures Lab', 'code': 'DSLAB1', 'credits': 1.5, 'grade': 'S', 'semester': '1'},
        {'subject': 'Communicative English', 'code': 'CENG1', 'credits': 2.0, 'grade': 'A', 'semester': '1'},
        {'subject': 'Comm English Lab', 'code': 'CENGLAB1', 'credits': 1.0, 'grade': 'A', 'semester': '1'},
        {'subject': 'Chemistry', 'code': 'CHEM1', 'credits': 3.0, 'grade': 'C', 'semester': '1'},
        {'subject': 'Chemistry Lab', 'code': 'CHEMLAB1', 'credits': 1.0, 'grade': 'S', 'semester': '1'},
        {'subject': 'Basic Civil & Mech Engg', 'code': 'BCME1', 'credits': 3.0, 'grade': 'C', 'semester': '1'},
        {'subject': 'Engg Workshop', 'code': 'EW1', 'credits': 1.5, 'grade': 'S', 'semester': '1'},
        {'subject': 'Health & Wellness', 'code': 'HW1', 'credits': 0.5, 'grade': 'A', 'semester': '1'},
    ]
    
    # Calculate using our TNP logic
    cgpa, backlogs, detailed_info = tnp.calculate_overall_cgpa_from_subjects(student_subjects, 'R23')
    
    print(f"Student ID: 23B81A1260")
    print(f"Regulation: R23")
    print()
    
    print("=== User's Manual Calculation ===")
    print(f"Expected CGPA: 7.48")
    print(f"Expected Percentage: 69.8%")
    print(f"Expected Total Credits: 41.5")
    print(f"Expected Total Grade Points: 310.5")
    print()
    
    print("=== Our TNP System Results ===")
    print(f"Calculated CGPA: {cgpa}")
    print(f"Calculated Backlogs: {backlogs}")
    
    # Calculate percentage using our formula vs user's formula
    our_percentage = tnp.convert_cgpa_to_percentage(cgpa, 'R23')
    user_formula_percentage = (cgpa - 0.5) * 10 if cgpa > 0.5 else 0
    
    print(f"Our Percentage (CGPA-0.75)×10: {our_percentage}%")
    print(f"User's Formula (CGPA-0.5)×10: {user_formula_percentage:.1f}%")
    print()
    
    print("=== Semester Breakdown ===")
    for sem_data in detailed_info['semester_sgpas']:
        print(f"Semester {sem_data['semester']}: SGPA = {sem_data['sgpa']}, Credits = {sem_data['credits']}, Subjects = {sem_data['subject_count']}")
    
    print()
    print("=== Grade Point Mapping (R23) ===")
    r23_map = tnp.get_grade_points_map('R23')
    for grade in ['S', 'A', 'B', 'C', 'D', 'E', 'F']:
        print(f"{grade} = {r23_map.get(grade)} points")
    
    print()
    print("=== Manual Verification ===")
    
    # Manual calculation to match user's method
    total_grade_points = 0
    total_credits = 0
    
    print("\nDetailed Subject Analysis:")
    print("Subject | Grade | Credits | Points | Weighted")
    print("-" * 60)
    
    for subject in student_subjects:
        if subject['credits'] > 0:  # Exclude non-credit subjects
            grade = subject['grade']
            credits = subject['credits']
            
            # Handle COMPLETE grade for non-credit subjects
            if grade == 'COMPLETE':
                continue
                
            points = r23_map.get(grade, 0)
            weighted = credits * points
            
            total_credits += credits
            total_grade_points += weighted
            
            print(f"{subject['subject'][:25]:25} | {grade:5} | {credits:7.1f} | {points:6} | {weighted:8.1f}")
    
    print("-" * 60)
    print(f"{'TOTALS':25} | {'':5} | {total_credits:7.1f} | {'':6} | {total_grade_points:8.1f}")
    
    manual_cgpa = total_grade_points / total_credits if total_credits > 0 else 0
    
    print(f"\nManual CGPA = {total_grade_points} / {total_credits} = {manual_cgpa:.2f}")
    print(f"User Expected: 7.48")
    print(f"Our System: {cgpa}")
    print(f"Manual Calc: {manual_cgpa:.2f}")
    print()
    
    # Check if calculations match
    user_expected = 7.48
    tolerance = 0.02
    
    print("=== Comparison Results ===")
    print(f"User's Expected CGPA: {user_expected}")
    print(f"Our System CGPA: {cgpa}")
    print(f"Match (within {tolerance}): {abs(cgpa - user_expected) <= tolerance}")
    
    if abs(cgpa - user_expected) > tolerance:
        print("\n⚠️  DISCREPANCY FOUND!")
        print(f"Difference: {abs(cgpa - user_expected):.3f}")
        print("Possible causes:")
        print("1. Different grade point mapping")
        print("2. Different percentage formula")
        print("3. Non-credit subject handling")
        print("4. Semester grouping differences")
    else:
        print("\n✅ CGPA CALCULATION IS CORRECT!")
    
    # Check percentage formula difference
    print(f"\nPercentage Formula Comparison:")
    print(f"Our formula (CGPA-0.75)×10: {our_percentage}%")
    print(f"User's formula (CGPA-0.5)×10: {user_formula_percentage:.1f}%")
    print(f"Expected by user: 69.8%")

if __name__ == "__main__":
    test_exact_student_data()
