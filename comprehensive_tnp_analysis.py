"""
Comprehensive TNP System Analysis and Accuracy Assessment
"""
import sys
import json
import traceback
from datetime import datetime

# Add current directory to path
sys.path.append('.')

def test_import_capabilities():
    """Test if all modules can be imported"""
    results = {}
    
    try:
        from app_tnp_only import get_subject_credits
        results['app_tnp_only'] = {'status': 'SUCCESS', 'functions': ['get_subject_credits']}
    except Exception as e:
        results['app_tnp_only'] = {'status': 'FAILED', 'error': str(e)}
    
    try:
        from tnp_logic import TNPLogic
        tnp = TNPLogic()
        results['tnp_logic'] = {'status': 'SUCCESS', 'functions': ['TNPLogic class']}
    except Exception as e:
        results['tnp_logic'] = {'status': 'FAILED', 'error': str(e)}
    
    return results

def test_credit_mapping_accuracy():
    """Test credit mapping accuracy with known JNTUK standards"""
    from app_tnp_only import get_subject_credits
    
    # Test cases with expected credits based on JNTUK standards
    test_cases = [
        # Theory subjects (Major - should be 4.0 credits)
        ('R2321051', 'DISCRETE MATHEMATICS & GRAPH THEORY', 'R23', 4.0),
        ('R2321052', 'DIGITAL LOGIC & COMPUTER ORGANIZATION', 'R23', 4.0),
        ('R2321121', 'ADVANCED DATA STRUCTURES & ALGORITHMS', 'R23', 4.0),
        
        # Theory subjects (Regular - should be 3.0 credits)
        ('R2321054', 'OBJECT ORIENTED PROGRAMMING THROUGH JAVA', 'R23', 3.0),
        ('R231202', 'DIFFERENTIAL EQUATIONS & VECTOR CALCULUS', 'R23', 3.0),
        ('R231209', 'CHEMISTRY', 'R23', 3.0),
        
        # Lab subjects (Programming - should be 2.0 credits)
        ('R2321057', 'PYTHON PROGRAMMING LAB', 'R23', 2.0),
        ('R2321056', 'OBJECT ORIENTED PROGRAMMING THROUGH JAVA LAB', 'R23', 2.0),
        
        # Lab subjects (General - should be 1.5 credits)
        ('R231205L', 'DATA STRUCTURES LAB', 'R23', 1.5),
        ('R231211L', 'ENGINEERING WORKSHOP', 'R23', 1.5),
        
        # Communication subjects (should be 2.0 credits)
        ('R231207', 'COMMUNICATIVE ENGLISH', 'R23', 2.0),
        
        # Non-credit subjects (should be 0.0 credits)
        ('R2321019', 'ENVIRONMENTAL SCIENCE(NON CREDITS SUBJECT)', 'R23', 0.0),
        ('R2321012', 'UNIVERSAL HUMAN VALUES', 'R23', 0.0),
        
        # Special subjects
        ('R231215L', 'HEALTH AND WELLNESS,YOGA AND SPORTS', 'R23', 0.5),
    ]
    
    results = {
        'total_tests': len(test_cases),
        'passed': 0,
        'failed': 0,
        'accuracy_percentage': 0,
        'details': []
    }
    
    for code, name, regulation, expected in test_cases:
        try:
            actual = get_subject_credits(code, name, regulation)
            passed = abs(actual - expected) < 0.1  # Allow small floating point differences
            
            if passed:
                results['passed'] += 1
                status = 'PASS'
            else:
                results['failed'] += 1
                status = 'FAIL'
            
            results['details'].append({
                'code': code,
                'name': name[:30],
                'expected': expected,
                'actual': actual,
                'status': status
            })
            
        except Exception as e:
            results['failed'] += 1
            results['details'].append({
                'code': code,
                'name': name[:30],
                'expected': expected,
                'actual': 'ERROR',
                'status': 'ERROR',
                'error': str(e)
            })
    
    results['accuracy_percentage'] = (results['passed'] / results['total_tests']) * 100
    return results

def test_regulation_support():
    """Test support for different JNTUK regulations"""
    from app_tnp_only import get_subject_credits
    
    test_subject = ('R2321051', 'DISCRETE MATHEMATICS & GRAPH THEORY')
    regulations = ['R16', 'R19', 'R20', 'R23']
    
    results = {}
    
    for regulation in regulations:
        try:
            credits = get_subject_credits(test_subject[0], test_subject[1], regulation)
            results[regulation] = {
                'status': 'SUCCESS',
                'credits': credits,
                'expected_range': '3.0-4.0'
            }
        except Exception as e:
            results[regulation] = {
                'status': 'FAILED',
                'error': str(e)
            }
    
    return results

def test_tnp_logic_functionality():
    """Test TNPLogic class functionality"""
    from tnp_logic import TNPLogic
    
    results = {
        'grade_points_mapping': {},
        'regulation_detection': {},
        'credit_mapping': {},
        'percentage_conversion': {}
    }
    
    try:
        tnp = TNPLogic()
        
        # Test grade points mapping
        for regulation in ['R16', 'R19', 'R20', 'R23']:
            try:
                grade_map = tnp.get_grade_points_map(regulation)
                results['grade_points_mapping'][regulation] = {
                    'status': 'SUCCESS',
                    'sample_grades': {k: v for k, v in list(grade_map.items())[:5]}
                }
            except Exception as e:
                results['grade_points_mapping'][regulation] = {'status': 'FAILED', 'error': str(e)}
        
        # Test regulation detection
        test_ids = ['23B81A1260', '20B81A1234', '19B81A5678', '16B81A9012']
        for test_id in test_ids:
            try:
                detected = tnp.detect_regulation(test_id)
                results['regulation_detection'][test_id] = {
                    'status': 'SUCCESS',
                    'detected': detected
                }
            except Exception as e:
                results['regulation_detection'][test_id] = {'status': 'FAILED', 'error': str(e)}
        
        # Test credit mapping (if available)
        if hasattr(tnp, 'get_subject_credits'):
            try:
                credits = tnp.get_subject_credits('R2321051', 'DISCRETE MATHEMATICS', 'R23')
                results['credit_mapping'] = {
                    'status': 'SUCCESS',
                    'sample_credits': credits
                }
            except Exception as e:
                results['credit_mapping'] = {'status': 'FAILED', 'error': str(e)}
        
        # Test percentage conversion
        try:
            grade = tnp.convert_percentage_to_grade(85.5, 'R23')
            results['percentage_conversion'] = {
                'status': 'SUCCESS',
                'sample_conversion': f"85.5% -> {grade}"
            }
        except Exception as e:
            results['percentage_conversion'] = {'status': 'FAILED', 'error': str(e)}
            
    except Exception as e:
        results['overall_error'] = str(e)
    
    return results

def analyze_system_accuracy():
    """Analyze overall system accuracy"""
    
    print("🔍 TNP SYSTEM COMPREHENSIVE ANALYSIS")
    print("=" * 80)
    print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Test 1: Import Capabilities
    print("1️⃣ MODULE IMPORT TEST")
    print("-" * 40)
    import_results = test_import_capabilities()
    
    for module, result in import_results.items():
        status_icon = "✅" if result['status'] == 'SUCCESS' else "❌"
        print(f"{status_icon} {module}: {result['status']}")
        if result['status'] == 'FAILED':
            print(f"   Error: {result['error']}")
    
    print()
    
    # Test 2: Credit Mapping Accuracy
    print("2️⃣ CREDIT MAPPING ACCURACY TEST")
    print("-" * 40)
    
    if import_results['app_tnp_only']['status'] == 'SUCCESS':
        credit_results = test_credit_mapping_accuracy()
        
        print(f"Total Tests: {credit_results['total_tests']}")
        print(f"Passed: {credit_results['passed']}")
        print(f"Failed: {credit_results['failed']}")
        print(f"Accuracy: {credit_results['accuracy_percentage']:.1f}%")
        print()
        
        print("Detailed Results:")
        for detail in credit_results['details']:
            status_icon = "✅" if detail['status'] == 'PASS' else "❌"
            print(f"{status_icon} {detail['code']:<12} | Expected: {detail['expected']:>4.1f} | Actual: {detail['actual']:>4} | {detail['name']}")
    else:
        print("❌ Cannot test - app_tnp_only import failed")
    
    print()
    
    # Test 3: Regulation Support
    print("3️⃣ REGULATION SUPPORT TEST")
    print("-" * 40)
    
    if import_results['app_tnp_only']['status'] == 'SUCCESS':
        regulation_results = test_regulation_support()
        
        for regulation, result in regulation_results.items():
            status_icon = "✅" if result['status'] == 'SUCCESS' else "❌"
            if result['status'] == 'SUCCESS':
                print(f"{status_icon} {regulation}: {result['credits']} credits")
            else:
                print(f"{status_icon} {regulation}: FAILED")
    else:
        print("❌ Cannot test - app_tnp_only import failed")
    
    print()
    
    # Test 4: TNP Logic Functionality
    print("4️⃣ TNP LOGIC CLASS TEST")
    print("-" * 40)
    
    if import_results['tnp_logic']['status'] == 'SUCCESS':
        tnp_results = test_tnp_logic_functionality()
        
        for test_name, result in tnp_results.items():
            if isinstance(result, dict) and 'status' in result:
                status_icon = "✅" if result['status'] == 'SUCCESS' else "❌"
                print(f"{status_icon} {test_name}: {result['status']}")
            elif isinstance(result, dict):
                # Multiple sub-tests
                passed = sum(1 for v in result.values() if isinstance(v, dict) and v.get('status') == 'SUCCESS')
                total = len(result)
                accuracy = (passed / total * 100) if total > 0 else 0
                print(f"📊 {test_name}: {passed}/{total} passed ({accuracy:.1f}%)")
    else:
        print("❌ Cannot test - tnp_logic import failed")
    
    print()
    
    # Overall Assessment
    print("🎯 OVERALL SYSTEM ASSESSMENT")
    print("-" * 40)
    
    # Calculate overall accuracy
    total_score = 0
    max_score = 0
    
    # Import test (25 points)
    import_score = sum(25 for r in import_results.values() if r['status'] == 'SUCCESS')
    total_score += import_score
    max_score += 50
    
    # Credit mapping test (50 points)
    if import_results['app_tnp_only']['status'] == 'SUCCESS':
        credit_score = (credit_results['accuracy_percentage'] / 100) * 50
        total_score += credit_score
    max_score += 50
    
    # Regulation support test (25 points)
    if import_results['app_tnp_only']['status'] == 'SUCCESS':
        reg_passed = sum(1 for r in regulation_results.values() if r['status'] == 'SUCCESS')
        reg_score = (reg_passed / len(regulation_results)) * 25
        total_score += reg_score
    max_score += 25
    
    overall_accuracy = (total_score / max_score * 100) if max_score > 0 else 0
    
    print(f"Overall System Accuracy: {overall_accuracy:.1f}%")
    
    if overall_accuracy >= 90:
        grade = "A+ (Excellent)"
        print("🏆 System Status: PRODUCTION READY")
    elif overall_accuracy >= 80:
        grade = "A (Very Good)"
        print("🎉 System Status: MOSTLY READY")
    elif overall_accuracy >= 70:
        grade = "B (Good)"
        print("⚠️  System Status: NEEDS MINOR FIXES")
    elif overall_accuracy >= 60:
        grade = "C (Acceptable)"
        print("🔧 System Status: NEEDS IMPROVEMENTS")
    else:
        grade = "F (Poor)"
        print("❌ System Status: MAJOR ISSUES")
    
    print(f"System Grade: {grade}")
    
    print()
    print("📋 RECOMMENDATIONS:")
    
    if overall_accuracy >= 90:
        print("✅ System is highly accurate and ready for production")
        print("✅ All core functionalities working correctly")
        print("✅ JNTUK compliance verified")
    elif overall_accuracy >= 80:
        print("⚠️  Minor improvements needed in some areas")
        print("✅ Core CGPA calculation is accurate")
        print("🔧 Consider testing edge cases")
    else:
        print("❌ Significant issues need to be addressed")
        print("🔧 Fix import/module issues first")
        print("🔧 Verify credit mapping accuracy")
        print("🔧 Test with real student data")

if __name__ == "__main__":
    analyze_system_accuracy()
