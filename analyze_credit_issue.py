"""
Analyze the credit structure in the database
"""
import json

# Read the comprehensive data file
with open('student_23B81A1260_comprehensive_data.json', 'r') as f:
    data = json.load(f)

print("CREDIT ANALYSIS FOR STUDENT 23B81A1260")
print("="*60)

credit_counts = {}
subjects_with_zero_credits = []
subjects_with_nonzero_credits = []

for entry in data:
    if 'subjectGrades' in entry['data']:
        subjects = entry['data']['subjectGrades']
        for subject in subjects:
            credits = subject.get('credits', 'MISSING')
            code = subject.get('code', 'N/A')
            name = subject.get('subject', 'N/A')[:40]
            grade = subject.get('grade', 'N/A')
            
            if credits == 0.0:
                subjects_with_zero_credits.append({
                    'code': code,
                    'name': name,
                    'grade': grade
                })
            else:
                subjects_with_nonzero_credits.append({
                    'code': code,
                    'name': name,
                    'grade': grade,
                    'credits': credits
                })
            
            # Count credit values
            if credits not in credit_counts:
                credit_counts[credits] = 0
            credit_counts[credits] += 1

print(f"\nCREDIT DISTRIBUTION:")
for credit_val, count in sorted(credit_counts.items()):
    print(f"  {credit_val:>6} credits: {count:>3} subjects")

print(f"\nSUBJECTS WITH NON-ZERO CREDITS ({len(subjects_with_nonzero_credits)}):")
for subject in subjects_with_nonzero_credits:
    print(f"  {subject['code']:12s} | {subject['credits']:>5} | {subject['grade']:>8s} | {subject['name']}")

print(f"\nSUBJECTS WITH ZERO CREDITS ({len(subjects_with_zero_credits)}):")
for subject in subjects_with_zero_credits[:10]:  # Show first 10
    print(f"  {subject['code']:12s} | {'0.0':>5} | {subject['grade']:>8s} | {subject['name']}")

if len(subjects_with_zero_credits) > 10:
    print(f"  ... and {len(subjects_with_zero_credits) - 10} more subjects with 0.0 credits")

print(f"\n⚠️  CRITICAL FINDING:")
print(f"   - Total subjects: {sum(credit_counts.values())}")
print(f"   - Zero credit subjects: {credit_counts.get(0.0, 0)}")
print(f"   - Non-zero credit subjects: {sum(credit_counts.values()) - credit_counts.get(0.0, 0)}")

# Check for theory subjects that should have 4 credits
theory_patterns = ['MATHEMATICS', 'PHYSICS', 'CHEMISTRY', 'PROGRAMMING', 'STRUCTURES', 'ALGORITHMS']
zero_credit_theory = []

for subject in subjects_with_zero_credits:
    for pattern in theory_patterns:
        if pattern in subject['name'].upper():
            zero_credit_theory.append(subject)
            break

if zero_credit_theory:
    print(f"\n⚠️  THEORY SUBJECTS WITH 0.0 CREDITS (Should be 3-4 credits):")
    for subject in zero_credit_theory:
        print(f"   {subject['code']:12s} | {subject['name']}")
