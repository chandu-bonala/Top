#!/usr/bin/env python3
"""
Test script to verify JNTUK SGPA/CGPA calculations with your exact examples
Including the failure scenario
"""

from tnp_logic import TNPLogic

def test_sgpa_with_failures():
    """Test SGPA calculation with failed subjects"""
    print("=== Testing SGPA Calculation (With Failures) ===")
    
    tnp = TNPLogic()
    
    # Your example with failures:
    # Math: 3 credits, Grade A (9 pts) → 3 × 9 = 27
    # Physics: 3 credits, Grade F (0 pts) → 3 × 0 = 0  
    # Data Structures: 3 credits, Grade S (10 pts) → 3 × 10 = 30
    # Python Lab: 2 credits, Grade F (0 pts) → 2 × 0 = 0
    # Physics Lab: 1.5 credits, Grade B (8 pts) → 1.5 × 8 = 12
    # Sum = 27 + 0 + 30 + 0 + 12 = 69
    # Total Credits = 3 + 3 + 3 + 2 + 1.5 = 12.5
    # SGPA = 69 ÷ 12.5 = 5.52
    
    semester_subjects = [
        {'subject': 'Math', 'code': 'MATH1', 'credits': 3.0, 'grade': 'A'},
        {'subject': 'Physics', 'code': 'PHY1', 'credits': 3.0, 'grade': 'F'},
        {'subject': 'Data Structures', 'code': 'DS1', 'credits': 3.0, 'grade': 'S'},
        {'subject': 'Python Lab', 'code': 'PYLAB1', 'credits': 2.0, 'grade': 'F'},
        {'subject': 'Physics Lab', 'code': 'PHYLAB1', 'credits': 1.5, 'grade': 'B'}
    ]
    
    sgpa, total_credits = tnp.calculate_sgpa(semester_subjects, 'R23')
    
    print(f"Expected SGPA: 5.52")
    print(f"Calculated SGPA: {sgpa}")
    print(f"Expected Credits: 12.5")
    print(f"Calculated Credits: {total_credits}")
    
    # Manual verification
    expected_points = (3 * 9) + (3 * 0) + (3 * 10) + (2 * 0) + (1.5 * 8)  # 27 + 0 + 30 + 0 + 12 = 69
    expected_sgpa = expected_points / 12.5  # 5.52
    
    print(f"Manual calculation: {expected_points} / {12.5} = {expected_sgpa}")
    print(f"Match: {abs(sgpa - expected_sgpa) < 0.01}")
    print()

def test_cgpa_with_failures():
    """Test CGPA calculation with multiple semesters including failures"""
    print("=== Testing CGPA Calculation (With Failures) ===")
    
    tnp = TNPLogic()
    
    # Your example:
    # Sem 1-1: SGPA = 8.16, Credits = 12.5
    # Sem 1-2: SGPA = 5.52, Credits = 12.5 (semester with failures)
    # Sem 2-1: SGPA = 8.50, Credits = 19.5
    # CGPA = (8.16×12.5) + (5.52×12.5) + (8.50×19.5) ÷ (12.5+12.5+19.5)
    # = (102 + 69 + 165.75) ÷ 44.5
    # = 336.75 ÷ 44.5 = 7.57
    
    semester_data = [
        {'sgpa': 8.16, 'credits': 12.5},
        {'sgpa': 5.52, 'credits': 12.5},
        {'sgpa': 8.50, 'credits': 19.5}
    ]
    
    cgpa = tnp.calculate_cgpa_from_sgpas(semester_data)
    
    print(f"Expected CGPA: 7.57")
    print(f"Calculated CGPA: {cgpa}")
    
    # Manual verification
    expected_weighted = (8.16 * 12.5) + (5.52 * 12.5) + (8.50 * 19.5)  # 102 + 69 + 165.75 = 336.75
    expected_cgpa = expected_weighted / 44.5  # 7.57
    
    print(f"Manual calculation: {expected_weighted} / 44.5 = {expected_cgpa}")
    print(f"Match: {abs(cgpa - expected_cgpa) < 0.01}")
    print()

def test_percentage_with_failures():
    """Test percentage conversion with failure scenario"""
    print("=== Testing Percentage Conversion (With Failures) ===")
    
    tnp = TNPLogic()
    
    # Your example:
    # CGPA = 7.57 → (7.57 − 0.75) × 10 = 68.2%
    
    cgpa = 7.57
    percentage = tnp.convert_cgpa_to_percentage(cgpa, 'R23')
    
    print(f"CGPA: {cgpa}")
    print(f"Expected Percentage: 68.2%")
    print(f"Calculated Percentage: {percentage}%")
    
    # Manual verification
    expected_percentage = (7.57 - 0.75) * 10  # 68.2
    
    print(f"Manual calculation: ({cgpa} - 0.75) × 10 = {expected_percentage}")
    print(f"Match: {abs(percentage - expected_percentage) < 0.01}")
    print()

def test_integrated_with_failures():
    """Test integrated calculation with real semester data including failures"""
    print("=== Testing Integrated Calculation (With Failures) ===")
    
    tnp = TNPLogic()
    
    # Create sample student data with failures
    all_subjects = [
        # Semester 1-1 (Good performance)
        {'subject': 'Math1', 'code': 'MATH1', 'credits': 3.0, 'grade': 'A', 'semester': '1'},
        {'subject': 'Physics1', 'code': 'PHY1', 'credits': 3.0, 'grade': 'A', 'semester': '1'},
        {'subject': 'Chemistry1', 'code': 'CHEM1', 'credits': 3.0, 'grade': 'S', 'semester': '1'},
        {'subject': 'English1', 'code': 'ENG1', 'credits': 2.0, 'grade': 'B', 'semester': '1'},
        {'subject': 'Lab1', 'code': 'LAB1', 'credits': 1.5, 'grade': 'A', 'semester': '1'},
        
        # Semester 1-2 (With failures - your example)
        {'subject': 'Math2', 'code': 'MATH2', 'credits': 3.0, 'grade': 'A', 'semester': '2'},
        {'subject': 'Physics2', 'code': 'PHY2', 'credits': 3.0, 'grade': 'F', 'semester': '2'},
        {'subject': 'DataStructures', 'code': 'DS1', 'credits': 3.0, 'grade': 'S', 'semester': '2'},
        {'subject': 'PythonLab', 'code': 'PYLAB1', 'credits': 2.0, 'grade': 'F', 'semester': '2'},
        {'subject': 'PhysicsLab', 'code': 'PHYLAB1', 'credits': 1.5, 'grade': 'B', 'semester': '2'},
        
        # Semester 2-1 (Good performance)
        {'subject': 'Math3', 'code': 'MATH3', 'credits': 4.0, 'grade': 'S', 'semester': '3'},
        {'subject': 'Programming', 'code': 'PROG1', 'credits': 3.0, 'grade': 'A', 'semester': '3'},
        {'subject': 'Database', 'code': 'DB1', 'credits': 3.0, 'grade': 'A', 'semester': '3'},
        {'subject': 'Networks', 'code': 'NET1', 'credits': 3.0, 'grade': 'S', 'semester': '3'},
        {'subject': 'OS', 'code': 'OS1', 'credits': 3.0, 'grade': 'B', 'semester': '3'},
        {'subject': 'LabWork', 'code': 'LAB3', 'credits': 3.5, 'grade': 'A', 'semester': '3'},
    ]
    
    cgpa, backlogs, detailed_info = tnp.calculate_overall_cgpa_from_subjects(all_subjects, 'R23')
    
    print(f"Total Subjects: {len(all_subjects)}")
    print(f"Calculated CGPA: {cgpa}")
    print(f"Backlogs (Failed subjects): {backlogs}")
    print(f"Calculation Method: {detailed_info['calculation_method']}")
    print(f"Semester Count: {detailed_info['semester_count']}")
    
    # Show semester breakdown
    print("\nSemester Breakdown:")
    for sem_data in detailed_info['semester_sgpas']:
        print(f"Semester {sem_data['semester']}: SGPA = {sem_data['sgpa']}, Credits = {sem_data['credits']}, Subjects = {sem_data['subject_count']}")
    
    # Calculate percentage
    percentage = tnp.convert_cgpa_to_percentage(cgpa, 'R23')
    print(f"\nPercentage: {percentage}%")
    
    # Expected manual calculation
    print("\nManual Verification:")
    print("Sem 1: Expected SGPA = (3×9 + 3×9 + 3×10 + 2×8 + 1.5×9) / 12.5 = (27+27+30+16+13.5) / 12.5 = 113.5/12.5 = 9.08")
    print("Sem 2: Expected SGPA = (3×9 + 3×0 + 3×10 + 2×0 + 1.5×8) / 12.5 = (27+0+30+0+12) / 12.5 = 69/12.5 = 5.52")
    print("Sem 3: Expected SGPA = (4×10 + 3×9 + 3×9 + 3×10 + 3×8 + 3.5×9) / 19.5 = (40+27+27+30+24+31.5) / 19.5 = 179.5/19.5 = 9.21")
    
    expected_cgpa = ((9.08 * 12.5) + (5.52 * 12.5) + (9.21 * 19.5)) / (12.5 + 12.5 + 19.5)
    print(f"Expected CGPA = ({9.08 * 12.5} + {5.52 * 12.5} + {9.21 * 19.5}) / 44.5 = {expected_cgpa:.2f}")
    
    print()

def test_backlog_counting():
    """Test that backlogs are counted correctly"""
    print("=== Testing Backlog Counting ===")
    
    tnp = TNPLogic()
    
    # Sample data with specific failures
    all_subjects = [
        {'subject': 'Math', 'code': 'MATH1', 'credits': 3.0, 'grade': 'A', 'semester': '1'},
        {'subject': 'Physics', 'code': 'PHY1', 'credits': 3.0, 'grade': 'F', 'semester': '1'},  # Backlog 1
        {'subject': 'Chemistry', 'code': 'CHEM1', 'credits': 3.0, 'grade': 'B', 'semester': '1'},
        {'subject': 'Programming', 'code': 'PROG1', 'credits': 3.0, 'grade': 'F', 'semester': '2'},  # Backlog 2
        {'subject': 'Database', 'code': 'DB1', 'credits': 3.0, 'grade': 'A', 'semester': '2'},
    ]
    
    cgpa, backlogs, detailed_info = tnp.calculate_overall_cgpa_from_subjects(all_subjects, 'R23')
    
    print(f"Total subjects: {len(all_subjects)}")
    print(f"Expected backlogs: 2 (Physics F + Programming F)")
    print(f"Calculated backlogs: {backlogs}")
    print(f"Match: {backlogs == 2}")
    print()

if __name__ == "__main__":
    print("JNTUK Formula Verification Test - With Failures")
    print("=" * 60)
    print()
    
    test_sgpa_with_failures()
    test_cgpa_with_failures()
    test_percentage_with_failures()
    test_backlog_counting()
    test_integrated_with_failures()
    
    print("=" * 60)
    print("Verification Complete!")
