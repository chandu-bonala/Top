"""
Compare CGPA calculation BEFORE and AFTER credit mapping fix
Using student 23B81A1260 data as example
"""
import json

# Sample subjects from the problematic student
sample_subjects = [
    # Failed theory subjects that had 0.0 credits in DB
    {'code': 'R2321051', 'subject': 'DISCRETE MATHEMATICS & GRAPH THEORY', 'grade': 'F', 'credits': 0.0},
    {'code': 'R2321052', 'subject': 'DIGITAL LOGIC & COMPUTER ORGANIZATION', 'grade': 'F', 'credits': 0.0},
    {'code': 'R2321054', 'subject': 'OBJECT ORIENTED PROGRAMMING THROUGH JAVA', 'grade': 'F', 'credits': 0.0},
    {'code': 'R2321121', 'subject': 'ADVANCED DATA STRUCTURES & ALGORITHMS', 'grade': 'F', 'credits': 0.0},
    
    # Passed subjects with correct credits
    {'code': 'R2321056', 'subject': 'OBJECT ORIENTED PROGRAMMING THROUGH JAVA LAB', 'grade': 'A', 'credits': 1.5},
    {'code': 'R2321057', 'subject': 'PYTHON PROGRAMMING LAB', 'grade': 'S', 'credits': 2.0},
    {'code': 'R231202', 'subject': 'DIFFERENTIAL EQUATIONS&VECTOR CALCULUS', 'grade': 'E', 'credits': 3.0},
    
    # Non-credit subjects
    {'code': 'R2321019', 'subject': 'ENVIRONMENTAL SCIENCE(NON CREDITS SUBJECT)', 'grade': 'COMPLETE', 'credits': 0.0},
]

# Grade points for R23
grade_points_r23 = {'S': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0, 'COMPLETE': 0}

def get_subject_credits_new(subject_code, subject_name):
    """New credit mapping logic"""
    name_upper = subject_name.upper().strip()
    
    # Non-credit subjects
    if 'ENVIRONMENTAL SCIENCE' in name_upper or 'NON CREDITS' in name_upper:
        return 0.0
    
    # Lab subjects
    if 'LAB' in name_upper:
        if 'PROGRAMMING' in name_upper or 'PYTHON' in name_upper:
            return 2.0
        else:
            return 1.5
    
    # Major theory subjects
    if any(pattern in name_upper for pattern in ['DISCRETE MATHEMATICS', 'DIGITAL LOGIC', 'DATA STRUCTURES', 'ALGORITHMS']):
        return 4.0
    
    # Regular theory subjects
    if any(pattern in name_upper for pattern in ['PROGRAMMING', 'MATHEMATICS', 'CALCULUS']):
        return 3.0
    
    return 3.0  # Default

def calculate_cgpa_old(subjects):
    """Old calculation using database credits"""
    total_credits = 0
    total_grade_points = 0
    
    for subject in subjects:
        grade = subject['grade']
        credits = subject['credits']  # Database value (0.0 for failed subjects)
        grade_points = grade_points_r23.get(grade, 0)
        
        total_credits += credits
        total_grade_points += (grade_points * credits)
    
    return total_grade_points / total_credits if total_credits > 0 else 0.0, total_credits

def calculate_cgpa_new(subjects):
    """New calculation using intelligent credit mapping"""
    total_credits = 0
    total_grade_points = 0
    
    for subject in subjects:
        grade = subject['grade']
        
        # Use new credit mapping
        db_credits = subject['credits']
        if db_credits > 0.0:
            credits = db_credits
        else:
            credits = get_subject_credits_new(subject['code'], subject['subject'])
        
        grade_points = grade_points_r23.get(grade, 0)
        
        total_credits += credits
        total_grade_points += (grade_points * credits)
    
    return total_grade_points / total_credits if total_credits > 0 else 0.0, total_credits

print("🔍 CGPA CALCULATION COMPARISON")
print("=" * 70)

print("\nSUBJECT ANALYSIS:")
for subject in sample_subjects:
    code = subject['code']
    name = subject['subject'][:40]
    grade = subject['grade']
    db_credits = subject['credits']
    new_credits = get_subject_credits_new(code, subject['subject']) if db_credits == 0.0 else db_credits
    
    print(f"{code:<12} | {grade:>5} | DB:{db_credits:>4.1f} → New:{new_credits:>4.1f} | {name}")

print("\n" + "=" * 70)

# Calculate using old method
cgpa_old, credits_old = calculate_cgpa_old(sample_subjects)
print(f"OLD METHOD (Database Credits):")
print(f"  Total Credits: {credits_old:.1f}")
print(f"  CGPA: {cgpa_old:.2f}")

print()

# Calculate using new method  
cgpa_new, credits_new = calculate_cgpa_new(sample_subjects)
print(f"NEW METHOD (Intelligent Mapping):")
print(f"  Total Credits: {credits_new:.1f}")
print(f"  CGPA: {cgpa_new:.2f}")

print()
print("🎯 IMPROVEMENT:")
print(f"  Credit difference: +{credits_new - credits_old:.1f} credits")
print(f"  CGPA difference: {cgpa_new - cgpa_old:+.2f}")

if credits_new > credits_old:
    print("✅ FIXED: Failed subjects now contribute proper credits to total")
    print("✅ RESULT: More accurate CGPA calculation")
else:
    print("⚠️  No change detected")

print("\n📝 EXPLANATION:")
print("   - Failed subjects previously had 0 credits → excluded from calculation")
print("   - Failed subjects now have proper credits → included in calculation") 
print("   - This gives correct credit totals and proper CGPA values")
