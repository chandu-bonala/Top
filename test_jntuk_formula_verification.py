#!/usr/bin/env python3
"""
Test script to verify JNTUK SGPA/CGPA calculation formulas
Tests the exact examples provided in the specification
"""

from tnp_logic import TNPLogic

def test_sgpa_calculation():
    """Test SGPA calculation with the provided example"""
    print("=== Testing SGPA Calculation ===")
    
    tnp = TNPLogic()
    
    # Example from specification:
    # Sub1: 3 credits, Grade A (9 pts) → 3 × 9 = 27
    # Sub2: 3 credits, Grade E (5 pts) → 3 × 5 = 15  
    # Sub3: 1.5 credits, Grade S (10 pts) → 1.5 × 10 = 15
    # Sum = 27 + 15 + 15 = 57
    # Total Credits = 3 + 3 + 1.5 = 7.5
    # SGPA = 57 ÷ 7.5 = 7.6
    
    semester_subjects = [
        {'subject': 'Subject 1', 'code': 'SUB1', 'credits': 3.0, 'grade': 'A'},
        {'subject': 'Subject 2', 'code': 'SUB2', 'credits': 3.0, 'grade': 'E'},
        {'subject': 'Subject 3', 'code': 'SUB3', 'credits': 1.5, 'grade': 'S'}
    ]
    
    sgpa, total_credits = tnp.calculate_sgpa(semester_subjects, 'R23')
    
    print(f"Expected SGPA: 7.60")
    print(f"Calculated SGPA: {sgpa}")
    print(f"Expected Credits: 7.5")
    print(f"Calculated Credits: {total_credits}")
    
    # Manual verification
    expected_points = (3 * 9) + (3 * 5) + (1.5 * 10)  # 27 + 15 + 15 = 57
    expected_sgpa = expected_points / 7.5  # 7.6
    
    print(f"Manual calculation: {expected_points} / {7.5} = {expected_sgpa}")
    print(f"Match: {abs(sgpa - expected_sgpa) < 0.01}")
    print()

def test_cgpa_calculation():
    """Test CGPA calculation with the provided example"""
    print("=== Testing CGPA Calculation ===")
    
    tnp = TNPLogic()
    
    # Example from specification:
    # Sem1: SGPA = 7.2, Credits = 20
    # Sem2: SGPA = 7.8, Credits = 22
    # CGPA = (7.2×20) + (7.8×22) ÷ (20+22)
    # = (144 + 171.6) ÷ 42
    # = 315.6 ÷ 42 = 7.51 (rounded to 7.49 in example)
    
    semester_data = [
        {'sgpa': 7.2, 'credits': 20},
        {'sgpa': 7.8, 'credits': 22}
    ]
    
    cgpa = tnp.calculate_cgpa_from_sgpas(semester_data)
    
    print(f"Expected CGPA: 7.51 (or 7.49 as in example)")
    print(f"Calculated CGPA: {cgpa}")
    
    # Manual verification
    expected_weighted = (7.2 * 20) + (7.8 * 22)  # 144 + 171.6 = 315.6
    expected_cgpa = expected_weighted / 42  # 7.514...
    
    print(f"Manual calculation: {expected_weighted} / 42 = {expected_cgpa}")
    print(f"Match: {abs(cgpa - expected_cgpa) < 0.02}")  # Allow small rounding difference
    print()

def test_percentage_conversion():
    """Test percentage conversion with the provided example"""
    print("=== Testing Percentage Conversion ===")
    
    tnp = TNPLogic()
    
    # Example from specification:
    # CGPA = 7.49 → (7.49 − 0.75) × 10 = 67.4%
    
    cgpa = 7.49
    percentage = tnp.convert_cgpa_to_percentage(cgpa, 'R23')
    
    print(f"CGPA: {cgpa}")
    print(f"Expected Percentage: 67.4%")
    print(f"Calculated Percentage: {percentage}%")
    
    # Manual verification
    expected_percentage = (7.49 - 0.75) * 10  # 67.4
    
    print(f"Manual calculation: ({cgpa} - 0.75) × 10 = {expected_percentage}")
    print(f"Match: {abs(percentage - expected_percentage) < 0.01}")
    print()

def test_integrated_calculation():
    """Test integrated calculation with semester data"""
    print("=== Testing Integrated Calculation ===")
    
    tnp = TNPLogic()
    
    # Create sample student data with semester-wise subjects
    all_subjects = [
        # Semester 1
        {'subject': 'Math', 'code': 'MATH1', 'credits': 4.0, 'grade': 'A', 'semester': '1'},
        {'subject': 'Physics', 'code': 'PHY1', 'credits': 3.0, 'grade': 'S', 'semester': '1'},
        {'subject': 'Chemistry', 'code': 'CHEM1', 'credits': 3.0, 'grade': 'B', 'semester': '1'},
        
        # Semester 2  
        {'subject': 'Math2', 'code': 'MATH2', 'credits': 4.0, 'grade': 'A', 'semester': '2'},
        {'subject': 'Programming', 'code': 'PROG1', 'credits': 3.0, 'grade': 'S', 'semester': '2'},
        {'subject': 'English', 'code': 'ENG1', 'credits': 2.0, 'grade': 'A', 'semester': '2'},
    ]
    
    cgpa, backlogs, detailed_info = tnp.calculate_overall_cgpa_from_subjects(all_subjects, 'R23')
    
    print(f"Subjects: {len(all_subjects)}")
    print(f"Calculated CGPA: {cgpa}")
    print(f"Backlogs: {backlogs}")
    print(f"Calculation Method: {detailed_info['calculation_method']}")
    print(f"Semester Count: {detailed_info['semester_count']}")
    
    # Show semester breakdown
    for sem_data in detailed_info['semester_sgpas']:
        print(f"Semester {sem_data['semester']}: SGPA = {sem_data['sgpa']}, Credits = {sem_data['credits']}")
    
    # Calculate percentage
    percentage = tnp.convert_cgpa_to_percentage(cgpa, 'R23')
    print(f"Percentage: {percentage}%")
    print()

def test_grade_mappings():
    """Test that grade mappings are correct for different regulations"""
    print("=== Testing Grade Mappings ===")
    
    tnp = TNPLogic()
    
    # R23 mapping: S=10, A=9, B=8, C=7, D=6, E=5, F=0
    r23_map = tnp.get_grade_points_map('R23')
    print("R23 Grade Mapping:")
    for grade in ['S', 'A', 'B', 'C', 'D', 'E', 'F']:
        print(f"  {grade} = {r23_map.get(grade, 'N/A')} points")
    
    print("\nExpected R23: S=10, A=9, B=8, C=7, D=6, E=5, F=0")
    r23_correct = (r23_map['S'] == 10 and r23_map['A'] == 9 and r23_map['B'] == 8 and 
                   r23_map['C'] == 7 and r23_map['D'] == 6 and r23_map['E'] == 5 and r23_map['F'] == 0)
    print(f"R23 Mapping Correct: {r23_correct}")
    print()

if __name__ == "__main__":
    print("JNTUK Formula Verification Test")
    print("=" * 50)
    print()
    
    test_grade_mappings()
    test_sgpa_calculation()
    test_cgpa_calculation()
    test_percentage_conversion()
    test_integrated_calculation()
    
    print("=" * 50)
    print("Verification Complete!")
