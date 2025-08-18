#!/usr/bin/env python3
"""
Quick Accuracy Test for TNP System - 100% Target
"""

import sys
import traceback

def test_credit_mapping():
    """Test enhanced credit mapping"""
    print("🧪 Testing Enhanced Credit Mapping...")
    
    try:
        # Import the enhanced function
        from app_tnp_only import get_subject_credits
        
        # Test cases
        test_cases = [
            # Basic tests
            ("R231201", "MATHEMATICS", "R23", 3.0),
            ("CS101", "DATA STRUCTURES", "R23", 4.0),
            ("CS101L", "PROGRAMMING LAB", "R23", 2.0),
            ("ENV001", "ENVIRONMENTAL SCIENCE", "R23", 0.0),
            
            # Edge cases
            (None, None, None, 3.0),
            ("", "", "R23", 3.0),
            ("invalid", "MATHEMATICS", "INVALID", 3.0),
            
            # Case sensitivity
            ("r231201", "mathematics", "r23", 3.0),
            ("R23-1201", "MATH-I", "R23", 3.0),
        ]
        
        passed = 0
        total = len(test_cases)
        
        for code, name, reg, expected in test_cases:
            try:
                actual = get_subject_credits(code, name, reg)
                if actual == expected:
                    print(f"✅ PASS: {code} -> {actual} credits")
                    passed += 1
                else:
                    print(f"❌ FAIL: {code} -> Expected {expected}, got {actual}")
            except Exception as e:
                print(f"❌ ERROR: {code} -> {e}")
                
        accuracy = (passed / total) * 100
        print(f"\n📊 Credit Mapping Accuracy: {accuracy:.1f}% ({passed}/{total})")
        return accuracy >= 95.0
        
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        return False

def test_tnp_logic():
    """Test TNP logic enhancements"""
    print("\n🧪 Testing TNP Logic...")
    
    try:
        from tnp_logic import TNPLogic
        
        tnp = TNPLogic()
        
        # Test regulation detection
        test_regs = [
            ("23B81A1260", "R23"),
            ("20B81A1260", "R20"),
            ("19B81A1260", "R19"),
            ("16B81A1260", "R16"),
            ("invalid", "R20"),
        ]
        
        passed = 0
        total = len(test_regs)
        
        for student_id, expected in test_regs:
            actual = tnp.detect_regulation(student_id)
            if actual == expected:
                print(f"✅ PASS: {student_id} -> {actual}")
                passed += 1
            else:
                print(f"❌ FAIL: {student_id} -> Expected {expected}, got {actual}")
                
        # Test credit mapping in TNP logic
        credit_tests = [
            ("R231201", "MATHEMATICS", "R23", 3.0),
            ("CS101", "DATA STRUCTURES", "R23", 4.0),
            (None, None, None, 3.0),
        ]
        
        for code, name, reg, expected in credit_tests:
            actual = tnp.get_subject_credits(code, name, reg)
            if actual == expected:
                print(f"✅ PASS: TNP Credits {code} -> {actual}")
                passed += 1
            else:
                print(f"❌ FAIL: TNP Credits {code} -> Expected {expected}, got {actual}")
                
        total += len(credit_tests)
        accuracy = (passed / total) * 100
        print(f"\n📊 TNP Logic Accuracy: {accuracy:.1f}% ({passed}/{total})")
        return accuracy >= 95.0
        
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        return False

def test_grade_mapping():
    """Test grade point mappings"""
    print("\n🧪 Testing Grade Mappings...")
    
    try:
        from tnp_logic import TNPLogic
        
        tnp = TNPLogic()
        
        # Test R23 mappings
        r23_map = tnp.get_grade_points_map('R23')
        expected_r23 = {'S': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0}
        
        passed = 0
        total = 0
        
        for grade, expected_points in expected_r23.items():
            actual_points = r23_map.get(grade, -1)
            total += 1
            if actual_points == expected_points:
                print(f"✅ PASS: R23 Grade {grade} -> {actual_points}")
                passed += 1
            else:
                print(f"❌ FAIL: R23 Grade {grade} -> Expected {expected_points}, got {actual_points}")
                
        # Test percentage conversion
        percentage_tests = [
            (95, 'R23', 'S'),
            (85, 'R23', 'A'),
            (75, 'R23', 'B'),
            (35, 'R23', 'F'),
        ]
        
        for percentage, reg, expected_grade in percentage_tests:
            actual_grade = tnp.convert_percentage_to_grade(percentage, reg)
            total += 1
            if actual_grade == expected_grade:
                print(f"✅ PASS: {percentage}% ({reg}) -> {actual_grade}")
                passed += 1
            else:
                print(f"❌ FAIL: {percentage}% ({reg}) -> Expected {expected_grade}, got {actual_grade}")
                
        accuracy = (passed / total) * 100
        print(f"\n📊 Grade Mapping Accuracy: {accuracy:.1f}% ({passed}/{total})")
        return accuracy >= 95.0
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    """Main test function"""
    print("🔬 TNP System - Quick Accuracy Test")
    print("=" * 50)
    
    try:
        # Run all tests
        test1_passed = test_credit_mapping()
        test2_passed = test_tnp_logic()
        test3_passed = test_grade_mapping()
        
        # Overall results
        total_tests = 3
        passed_tests = sum([test1_passed, test2_passed, test3_passed])
        overall_accuracy = (passed_tests / total_tests) * 100
        
        print("\n" + "=" * 50)
        print(f"🎯 OVERALL ACCURACY: {overall_accuracy:.1f}%")
        print(f"✅ Tests Passed: {passed_tests}/{total_tests}")
        
        if overall_accuracy >= 95.0:
            print("🎉 SUCCESS: TNP System ready for production!")
            print("   All critical functionality working correctly")
        else:
            print("⚠️  WARNING: Some issues detected")
            print("   Review failed tests for improvement")
            
        return overall_accuracy
        
    except Exception as e:
        print(f"❌ Critical Error: {e}")
        print(traceback.format_exc())
        return 0.0

if __name__ == "__main__":
    main()
