"""
JNTUK R23 Standard Credit Structure for CSE Branch
"""

R23_CSE_SUBJECT_CREDITS = {
    # Semester 1 (22 credits total)
    'R231201': 3,  # Engineering Mathematics-I
    'R231202': 3,  # Differential Equations & Vector Calculus  
    'R231203': 3,  # Engineering Physics
    'R231204': 3,  # Programming in C
    'R231205': 3,  # Data Structures
    'R231206': 3,  # Engineering Graphics
    'R231207': 2,  # Communicative English
    'R231205L': 1.5,  # Data Structures Lab
    'R231207L': 1,  # Communicative English Lab
    'R231208L': 1.5,  # Physics Lab
    'R231209L': 1,  # Chemistry Lab
    'R231211L': 1.5,  # Engineering Workshop
    'R231215L': 0.5,  # Health and Wellness
    
    # Common theory subject patterns
    'MATHEMATICS': 3,
    'PHYSICS': 3,
    'CHEMISTRY': 3,
    'PROGRAMMING': 3,
    'DATA_STRUCTURES': 4,
    'ALGORITHMS': 4,
    'DISCRETE_MATHEMATICS': 4,
    'DIGITAL_LOGIC': 4,
    'COMPUTER_ORGANIZATION': 4,
    'OOP': 3,
    
    # Lab patterns
    'LAB': 1.5,  # Most labs
    'PROGRAMMING_LAB': 2,  # Programming labs
    'WORKSHOP': 1.5,
    'SEMINAR': 1,
}

def get_credits_for_subject(subject_code, subject_name):
    """Get proper credits for a subject based on code or name patterns"""
    
    # Direct code mapping
    if subject_code in R23_CSE_SUBJECT_CREDITS:
        return R23_CSE_SUBJECT_CREDITS[subject_code]
    
    # Pattern matching on subject name
    name_upper = subject_name.upper()
    
    if 'LAB' in name_upper:
        if 'PROGRAMMING' in name_upper or 'PYTHON' in name_upper:
            return 2.0
        else:
            return 1.5
    elif 'WORKSHOP' in name_upper:
        return 1.5
    elif 'SEMINAR' in name_upper or 'PROJECT' in name_upper:
        return 1.0
    elif any(keyword in name_upper for keyword in ['MATHEMATICS', 'PHYSICS', 'CHEMISTRY']):
        return 3.0
    elif any(keyword in name_upper for keyword in ['DATA STRUCTURES', 'ALGORITHMS', 'DISCRETE', 'DIGITAL LOGIC', 'COMPUTER ORGANIZATION']):
        return 4.0
    elif 'PROGRAMMING' in name_upper or 'JAVA' in name_upper:
        return 3.0
    elif 'ENGLISH' in name_upper and 'LAB' not in name_upper:
        return 2.0
    elif 'ENVIRONMENTAL' in name_upper:
        return 0.0  # Non-credit subject
    elif 'HUMAN VALUES' in name_upper:
        return 0.0  # Non-credit subject
    else:
        return 3.0  # Default theory subject

# Test with your problematic subjects
test_subjects = [
    ('R2321051', 'DISCRETE MATHEMATICS & GRAPH THEORY'),
    ('R2321052', 'DIGITAL LOGIC & COMPUTER ORGANIZATION'),
    ('R2321054', 'OBJECT ORIENTED PROGRAMMING THROUGH JAVA'),
    ('R2321121', 'ADVANCED DATA STRUCTURES & ALGORITHMS'),
    ('R231205', 'DATA STRUCTURES'),
    ('R231209', 'CHEMISTRY'),
    ('R2321056', 'OBJECT ORIENTED PROGRAMMING THROUGH JAVA LAB'),
    ('R2321057', 'PYTHON PROGRAMMING LAB'),
    ('R2321019', 'ENVIRONMENTAL SCIENCE(NON CREDITS SUBJECT)'),
]

print("CORRECTED CREDIT MAPPING:")
print("="*60)
for code, name in test_subjects:
    correct_credits = get_credits_for_subject(code, name)
    print(f"{code:12s} | {correct_credits:>4} | {name}")

print(f"\nTotal credits for these test subjects: {sum(get_credits_for_subject(code, name) for code, name in test_subjects)}")
