#!/usr/bin/env python3
"""
Debug credit count discrepancy for student 23B81A1260
"""

def debug_credit_discrepancy():
    print("=== Credit Count Analysis ===")
    print()
    
    # Your manual calculation from images
    print("From Image 1 (2nd Year):")
    image1_subjects = [
        ('UNIVERSAL HUMAN VALUES', 'C', 3.0),
        ('ENV SCI (Non-credit)', 'COMPLETE', 0.0),  # Excluded
        ('DISCRETE MATHS', 'C', 3.0),
        ('DIGITAL LOGIC', 'D', 3.0),
        ('OOP JAVA (Theory)', 'A', 3.0),
        ('OOP JAVA Lab', 'S', 1.5),
        ('PYTHON LAB', 'S', 2.0),
        ('ADV DSA (Theory)', 'D', 3.0),
        ('ADV DSA Lab', 'S', 1.5)
    ]
    
    image1_credits = 0
    print("Subject | Credits")
    print("-" * 40)
    for subject, grade, credits in image1_subjects:
        if credits > 0:  # Exclude 0-credit subjects
            print(f"{subject[:30]:30} | {credits:7.1f}")
            image1_credits += credits
    print("-" * 40)
    print(f"{'Image 1 Total':30} | {image1_credits:7.1f}")
    print()
    
    print("From Image 2 (1st Year):")
    image2_subjects = [
        ('Diff Eqns & Vector Calc', 'D', 3.0),
        ('Data Structures', 'B', 3.0),
        ('Data Structures Lab', 'S', 1.5),
        ('Communicative English', 'A', 2.0),
        ('Comm English Lab', 'A', 1.0),
        ('Chemistry', 'C', 3.0),
        ('Chemistry Lab', 'S', 1.0),
        ('Basic Civil & Mech Engg', 'C', 3.0),
        ('Engg Workshop', 'S', 1.5),
        ('Health & Wellness', 'A', 0.5)
    ]
    
    image2_credits = 0
    print("Subject | Credits")
    print("-" * 40)
    for subject, grade, credits in image2_subjects:
        print(f"{subject[:30]:30} | {credits:7.1f}")
        image2_credits += credits
    print("-" * 40)
    print(f"{'Image 2 Total':30} | {image2_credits:7.1f}")
    print()
    
    total_credits = image1_credits + image2_credits
    print(f"Overall Total Credits: {image1_credits} + {image2_credits} = {total_credits}")
    print(f"Your mentioned total: 41.5")
    print(f"Our calculation: {total_credits}")
    print(f"Difference: {41.5 - total_credits}")
    print()
    
    # Grade points calculation with correct mapping
    print("=== Grade Points Calculation (O/S=10, A=9, B=8, C=7, D=6, E=5) ===")
    
    grade_points = {'O': 10, 'S': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0}
    
    total_weighted = 0
    
    print("\nImage 1 calculations:")
    for subject, grade, credits in image1_subjects:
        if credits > 0:
            points = grade_points.get(grade, 0)
            weighted = credits * points
            total_weighted += weighted
            print(f"{subject[:25]:25} | {grade:1} | {credits:3.1f} × {points:2} = {weighted:5.1f}")
    
    print("\nImage 2 calculations:")
    for subject, grade, credits in image2_subjects:
        points = grade_points.get(grade, 0)
        weighted = credits * points
        total_weighted += weighted
        print(f"{subject[:25]:25} | {grade:1} | {credits:3.1f} × {points:2} = {weighted:5.1f}")
    
    print(f"\nTotal weighted points: {total_weighted}")
    print(f"Total credits: {total_credits}")
    print(f"CGPA = {total_weighted} ÷ {total_credits} = {total_weighted/total_credits:.2f}")
    
    print(f"\nYour expected: 310.5 ÷ 41.5 = 7.48")
    print(f"Corrected calc: {total_weighted} ÷ {total_credits} = {total_weighted/total_credits:.2f}")

if __name__ == "__main__":
    debug_credit_discrepancy()
