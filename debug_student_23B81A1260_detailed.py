#!/usr/bin/env python3
"""
Debug script to analyze student 23B81A1260 specifically
"""

from tnp_logic import TNPLogic
import json

def debug_student_23B81A1260():
    """Debug specific student calculation"""
    print("=== Debugging Student 23B81A1260 ===")
    
    tnp = TNPLogic()
    
    # According to your manual calculation, this student should have:
    # From attachment: CGPA = 7.97, Backlogs = 8, Percentage = 72.2%
    # From manual calc: CGPA = 6.97, Percentage = 62.2%
    
    # Let's create the data based on your manual analysis
    student_subjects = [
        # 1st Year subjects (with credits)
        {'subject': 'DIFFERENTIAL EQ & VECTOR CALCULUS', 'code': 'DEVC1', 'credits': 3.0, 'grade': 'E', 'semester': '1'},
        {'subject': 'DATA STRUCTURES', 'code': 'DS1', 'credits': 3.0, 'grade': 'F', 'semester': '1'},  # Assuming 3 credits
        {'subject': 'DATA STRUCTURES LAB', 'code': 'DSLAB1', 'credits': 1.5, 'grade': 'A', 'semester': '1'},
        {'subject': 'COMMUNICATIVE ENGLISH', 'code': 'CENG1', 'credits': 2.0, 'grade': 'D', 'semester': '1'},
        {'subject': 'COMMUNICATIVE ENGLISH LAB', 'code': 'CENGLAB1', 'credits': 1.0, 'grade': 'A', 'semester': '1'},
        {'subject': 'CHEMISTRY', 'code': 'CHEM1', 'credits': 3.0, 'grade': 'F', 'semester': '1'},  # Assuming 3 credits
        {'subject': 'CHEMISTRY LAB', 'code': 'CHEMLAB1', 'credits': 1.0, 'grade': 'A', 'semester': '1'},
        {'subject': 'BASIC CIVIL & MECH ENG', 'code': 'BCME1', 'credits': 3.0, 'grade': 'F', 'semester': '1'},  # Assuming 3 credits
        {'subject': 'ENGINEERING WORKSHOP', 'code': 'EW1', 'credits': 1.5, 'grade': 'A', 'semester': '1'},
        {'subject': 'HEALTH & WELLNESS', 'code': 'HW1', 'credits': 0.5, 'grade': 'A', 'semester': '1'},
        
        # 2nd Year 1st Sem subjects
        {'subject': 'UNIVERSAL HUMAN VALUES', 'code': 'UHV1', 'credits': 0.0, 'grade': 'F', 'semester': '3'},  # Non-credit
        {'subject': 'DISCRETE MATHS & GRAPH THEORY', 'code': 'DMGT1', 'credits': 3.0, 'grade': 'F', 'semester': '3'},  # Assuming 3 credits
        {'subject': 'DIGITAL LOGIC & COMP ORG', 'code': 'DLCO1', 'credits': 3.0, 'grade': 'F', 'semester': '3'},  # Assuming 3 credits
        {'subject': 'OOP THROUGH JAVA', 'code': 'OOP1', 'credits': 3.0, 'grade': 'F', 'semester': '3'},  # Assuming 3 credits
        {'subject': 'OOP THROUGH JAVA LAB', 'code': 'OOPLAB1', 'credits': 1.5, 'grade': 'A', 'semester': '3'},
        {'subject': 'PYTHON PROGRAMMING LAB', 'code': 'PYLAB1', 'credits': 2.0, 'grade': 'S', 'semester': '3'},
        {'subject': 'ADV. DATA STRUCTURES & ALGORITHMS', 'code': 'ADSA1', 'credits': 3.0, 'grade': 'F', 'semester': '3'},  # Assuming 3 credits
        {'subject': 'ADV. DATA STRUCTURES LAB', 'code': 'ADSALAB1', 'credits': 1.5, 'grade': 'A', 'semester': '3'},
    ]
    
    # Calculate using our TNP logic
    cgpa, backlogs, detailed_info = tnp.calculate_overall_cgpa_from_subjects(student_subjects, 'R23')
    percentage = tnp.convert_cgpa_to_percentage(cgpa, 'R23')
    
    print(f"Student ID: 23B81A1260")
    print(f"Regulation: R23")
    print()
    
    print("=== Our System Results ===")
    print(f"Calculated CGPA: {cgpa}")
    print(f"Calculated Backlogs: {backlogs}")
    print(f"Calculated Percentage: {percentage}%")
    print()
    
    print("=== Expected Results (from attachment) ===")
    print(f"Expected CGPA: 7.97")
    print(f"Expected Backlogs: 8")
    print(f"Expected Percentage: 72.2%")
    print()
    
    print("=== Manual Calculation Results ===")
    print(f"Manual CGPA: 6.97")
    print(f"Manual Percentage: 62.2%")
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
    
    # Let's manually calculate to see if we can match the attachment
    print("\n1st Year Calculation:")
    # Using R23 mapping: O=10, S=9, A=8, B=7, C=6, D=5, E=4, F=0
    sem1_weighted = (3*4) + (3*0) + (1.5*8) + (2*5) + (1*8) + (3*0) + (1*8) + (3*0) + (1.5*8) + (0.5*8)
    sem1_credits = 3 + 3 + 1.5 + 2 + 1 + 3 + 1 + 3 + 1.5 + 0.5
    sem1_sgpa = sem1_weighted / sem1_credits
    print(f"Weighted Points: {sem1_weighted}")
    print(f"Total Credits: {sem1_credits}")
    print(f"SGPA: {sem1_sgpa:.2f}")
    
    print("\n2nd Year Calculation:")
    sem3_weighted = (0*0) + (3*0) + (3*0) + (3*0) + (1.5*8) + (2*9) + (3*0) + (1.5*8)  # UHV has 0 credits
    sem3_credits = 0 + 3 + 3 + 3 + 1.5 + 2 + 3 + 1.5  # UHV excluded
    sem3_sgpa = sem3_weighted / sem3_credits if sem3_credits > 0 else 0
    print(f"Weighted Points: {sem3_weighted}")
    print(f"Total Credits: {sem3_credits}")
    print(f"SGPA: {sem3_sgpa:.2f}")
    
    print(f"\nOverall CGPA: {(sem1_weighted + sem3_weighted) / (sem1_credits + sem3_credits):.2f}")
    
    # Count backlogs (only credit subjects)
    backlog_count = 0
    for subject in student_subjects:
        if subject['grade'] == 'F' and subject['credits'] > 0:
            backlog_count += 1
            print(f"Backlog: {subject['subject']} ({subject['credits']} credits)")
    
    print(f"\nTotal Backlogs: {backlog_count}")

if __name__ == "__main__":
    debug_student_23B81A1260()
