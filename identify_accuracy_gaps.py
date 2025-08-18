"""
Comprehensive TNP System Accuracy Test
Identifies all areas needing improvement for 100% accuracy
"""
import sys
sys.path.append('.')

def identify_accuracy_gaps():
    """Find all areas that need improvement for 100% accuracy"""
    
    print("🔍 IDENTIFYING ACCURACY GAPS FOR 100% TARGET")
    print("=" * 70)
    
    gaps_found = []
    
    # Test 1: Credit mapping edge cases
    print("1️⃣ TESTING CREDIT MAPPING EDGE CASES")
    print("-" * 50)
    
    try:
        from app_tnp_only import get_subject_credits
        
        edge_cases = [
            # Mixed case handling
            ('r2321051', 'discrete mathematics & graph theory', 'r23'),
            ('R2321051', 'DISCRETE MATHEMATICS & GRAPH THEORY', 'R23'),
            
            # Special characters and formatting
            ('R231-205', 'DATA STRUCTURES & ALGORITHMS!!!', 'R23'),
            ('R231205L', 'Data Structures Lab (Practical)', 'R23'),
            
            # Unknown subjects
            ('R999999', 'UNKNOWN SUBJECT', 'R23'),
            ('', 'EMPTY CODE SUBJECT', 'R23'),
            (None, None, 'R23'),
            
            # Non-standard regulations
            ('R2321051', 'DISCRETE MATHEMATICS', 'R25'),
            ('R2321051', 'DISCRETE MATHEMATICS', ''),
            
            # Very long subject names
            ('R231205', 'ADVANCED DATA STRUCTURES AND ALGORITHMS WITH MACHINE LEARNING APPLICATIONS', 'R23'),
        ]
        
        for i, (code, name, regulation) in enumerate(edge_cases):
            try:
                credits = get_subject_credits(code or '', name or '', regulation)
                if not isinstance(credits, (int, float)) or credits < 0:
                    gaps_found.append(f"Invalid credit result for edge case {i+1}")
                    print(f"❌ Edge case {i+1}: Invalid result - {credits}")
                else:
                    print(f"✅ Edge case {i+1}: {credits} credits")
            except Exception as e:
                gaps_found.append(f"Edge case {i+1} failed: {str(e)}")
                print(f"❌ Edge case {i+1}: Exception - {str(e)[:40]}")
                
    except Exception as e:
        gaps_found.append(f"Credit mapping import failed: {str(e)}")
        print(f"❌ Cannot test - import failed: {e}")
    
    # Test 2: Grade point mapping accuracy
    print(f"\n2️⃣ TESTING GRADE POINT MAPPING ACCURACY")
    print("-" * 50)
    
    try:
        from tnp_logic import TNPLogic
        tnp = TNPLogic()
        
        # Expected grade mappings
        expected_mappings = {
            'R23': {'S': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0},
            'R20': {'A+': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0},
            'R19': {'O': 10, 'S': 9, 'A': 8, 'B': 7, 'C': 6, 'D': 5, 'F': 0},
            'R16': {'O': 10, 'S': 9, 'A': 8, 'B': 7, 'C': 6, 'D': 5, 'F': 0},
        }
        
        for regulation, expected in expected_mappings.items():
            try:
                actual = tnp.get_grade_points_map(regulation)
                
                for grade, expected_points in expected.items():
                    if grade not in actual:
                        gaps_found.append(f"{regulation}: Missing grade {grade}")
                        print(f"❌ {regulation}: Missing grade {grade}")
                    elif actual[grade] != expected_points:
                        gaps_found.append(f"{regulation}: {grade} = {actual[grade]}, expected {expected_points}")
                        print(f"❌ {regulation}: {grade} = {actual[grade]}, expected {expected_points}")
                    else:
                        print(f"✅ {regulation}: {grade} = {actual[grade]}")
                        
            except Exception as e:
                gaps_found.append(f"{regulation} grade mapping failed: {str(e)}")
                print(f"❌ {regulation}: Error - {str(e)[:40]}")
                
    except Exception as e:
        gaps_found.append(f"TNP Logic import failed: {str(e)}")
        print(f"❌ Cannot test TNP Logic: {e}")
    
    # Test 3: CGPA calculation precision
    print(f"\n3️⃣ TESTING CGPA CALCULATION PRECISION")
    print("-" * 50)
    
    precision_test_cases = [
        {
            'name': 'High precision test',
            'subjects': [
                {'code': 'R231202', 'subject': 'MATHEMATICS', 'grade': 'S', 'expected_credits': 3.0},
                {'code': 'R231205', 'subject': 'DATA STRUCTURES', 'grade': 'A', 'expected_credits': 4.0},
                {'code': 'R231207L', 'subject': 'ENGLISH LAB', 'grade': 'S', 'expected_credits': 1.0},
            ],
            'expected_cgpa': 9.25  # (3*10 + 4*9 + 1*10) / (3+4+1) = 76/8 = 9.5
        }
    ]
    
    try:
        from app_tnp_only import get_subject_credits
        grade_points = {'S': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0}
        
        for test_case in precision_test_cases:
            total_credits = 0
            total_grade_points = 0
            
            print(f"Testing: {test_case['name']}")
            
            for subject in test_case['subjects']:
                credits = get_subject_credits(subject['code'], subject['subject'], 'R23')
                grade_point = grade_points[subject['grade']]
                
                if abs(credits - subject['expected_credits']) > 0.01:
                    gaps_found.append(f"Credit mismatch: {subject['code']} = {credits}, expected {subject['expected_credits']}")
                    print(f"❌ {subject['code']}: {credits} credits, expected {subject['expected_credits']}")
                else:
                    print(f"✅ {subject['code']}: {credits} credits")
                
                total_credits += credits
                total_grade_points += (grade_point * credits)
            
            calculated_cgpa = total_grade_points / total_credits if total_credits > 0 else 0
            
            # Allow small floating point differences
            if abs(calculated_cgpa - test_case['expected_cgpa']) > 0.01:
                gaps_found.append(f"CGPA precision issue: calculated {calculated_cgpa:.3f}, expected {test_case['expected_cgpa']:.3f}")
                print(f"❌ CGPA: {calculated_cgpa:.3f}, expected {test_case['expected_cgpa']:.3f}")
            else:
                print(f"✅ CGPA: {calculated_cgpa:.3f}")
                
    except Exception as e:
        gaps_found.append(f"CGPA precision test failed: {str(e)}")
        print(f"❌ CGPA precision test failed: {e}")
    
    # Test 4: Error handling robustness
    print(f"\n4️⃣ TESTING ERROR HANDLING ROBUSTNESS")
    print("-" * 50)
    
    error_test_cases = [
        (None, None, None),
        ('', '', ''),
        ('INVALID', 'INVALID', 'INVALID'),
        (123, 456, 789),  # Non-string inputs
        ('R231205', None, 'R23'),
        (None, 'DATA STRUCTURES', 'R23'),
    ]
    
    try:
        from app_tnp_only import get_subject_credits
        
        for i, (code, name, regulation) in enumerate(error_test_cases):
            try:
                credits = get_subject_credits(code, name, regulation)
                if isinstance(credits, (int, float)) and credits >= 0:
                    print(f"✅ Error case {i+1}: Handled gracefully ({credits} credits)")
                else:
                    gaps_found.append(f"Error case {i+1}: Invalid response - {credits}")
                    print(f"❌ Error case {i+1}: Invalid response - {credits}")
            except Exception as e:
                gaps_found.append(f"Error case {i+1}: Unhandled exception - {str(e)}")
                print(f"❌ Error case {i+1}: Exception - {str(e)[:40]}")
                
    except Exception as e:
        gaps_found.append(f"Error handling test failed: {str(e)}")
        print(f"❌ Error handling test failed: {e}")
    
    # Summary
    print(f"\n🎯 ACCURACY GAP ANALYSIS COMPLETE")
    print("=" * 70)
    
    if gaps_found:
        print(f"❌ GAPS FOUND: {len(gaps_found)} issues need fixing for 100% accuracy")
        print("\n🔧 ISSUES TO FIX:")
        for i, gap in enumerate(gaps_found, 1):
            print(f"   {i}. {gap}")
        
        return gaps_found
    else:
        print("✅ NO GAPS FOUND: System appears to be 100% accurate!")
        return []

if __name__ == "__main__":
    gaps = identify_accuracy_gaps()
    
    if gaps:
        print(f"\n📋 NEXT STEPS FOR 100% ACCURACY:")
        print("   1. Fix the identified issues")
        print("   2. Add comprehensive input validation")
        print("   3. Improve error handling")
        print("   4. Add more edge case coverage")
        print("   5. Re-run accuracy tests")
    else:
        print(f"\n🏆 CONGRATULATIONS: System is 100% accurate!")
