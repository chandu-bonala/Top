#!/usr/bin/env python3
"""
Final Accuracy Verification for TNP System - 100% Accuracy Target
Comprehensive testing of all enhancements and edge cases
"""

import sys
import json
import logging
from datetime import datetime
from typing import Dict, List, Any
import traceback

# Import the main TNP logic
try:
    from tnp_logic import TNPLogic
    from app_tnp_only import get_subject_credits
except ImportError as e:
    print(f"Error importing TNP modules: {e}")
    sys.exit(1)

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class FinalAccuracyVerifier:
    def __init__(self):
        self.tnp_logic = TNPLogic()
        self.test_results = []
        self.accuracy_issues = []
        
    def log_test(self, test_name: str, expected: Any, actual: Any, passed: bool = None):
        """Log test result with detailed information"""
        if passed is None:
            passed = expected == actual
            
        result = {
            'test_name': test_name,
            'expected': expected,
            'actual': actual,
            'passed': passed,
            'timestamp': datetime.now().isoformat()
        }
        
        self.test_results.append(result)
        
        if not passed:
            self.accuracy_issues.append({
                'test': test_name,
                'issue': f"Expected {expected}, got {actual}"
            })
            
        status = "✅ PASS" if passed else "❌ FAIL"
        logger.info(f"{status} | {test_name}: Expected={expected}, Actual={actual}")
        
    def test_enhanced_credit_mapping(self):
        """Test the enhanced credit mapping system with edge cases"""
        logger.info("🧪 Testing Enhanced Credit Mapping System...")
        
        # Test cases: (subject_code, subject_name, regulation, expected_credits)
        test_cases = [
            # Input validation tests
            (None, None, None, 3.0),
            ("", "", "R23", 3.0),
            ("R231201", None, "R23", 3.0),
            (None, "MATHEMATICS", "R23", 3.0),
            ("invalid", "MATHEMATICS", "INVALID_REG", 3.0),
            
            # Special character handling
            ("R23-1201", "MATHEMATICS-I", "R23", 3.0),
            ("R23_1201", "MATHEMATICS_I", "R23", 3.0),
            ("r231201", "mathematics", "r23", 3.0),  # Case insensitive
            
            # Non-credit subjects
            ("ENV001", "ENVIRONMENTAL SCIENCE", "R23", 0.0),
            ("HV001", "HUMAN VALUES AND PROFESSIONAL ETHICS", "R23", 0.0),
            ("CONST001", "CONSTITUTION OF INDIA", "R23", 0.0),
            
            # Lab subjects with enhanced detection
            ("R231205L", "PHYSICS LAB", "R23", 1.5),
            ("CS101L", "PROGRAMMING LAB", "R23", 2.0),
            ("CS201L", "DATA STRUCTURES LAB", "R23", 2.0),
            ("ENG101L", "ENGINEERING WORKSHOP", "R23", 1.5),
            ("COMM101L", "ENGLISH COMMUNICATION LAB", "R23", 1.0),
            
            # Programming subjects
            ("CS101", "C PROGRAMMING", "R23", 3.0),
            ("CS201", "JAVA PROGRAMMING", "R23", 3.0),
            ("CS301", "PYTHON PROGRAMMING", "R23", 3.0),
            
            # Major CSE subjects (should get 4.0 credits)
            ("CS301", "DATA STRUCTURES", "R23", 4.0),
            ("CS401", "ALGORITHMS", "R23", 4.0),
            ("CS501", "OPERATING SYSTEMS", "R23", 4.0),
            ("CS601", "COMPUTER NETWORKS", "R23", 4.0),
            ("CS701", "DATABASE MANAGEMENT SYSTEMS", "R23", 4.0),
            ("CS801", "SOFTWARE ENGINEERING", "R23", 4.0),
            ("CS901", "MACHINE LEARNING", "R23", 4.0),
            ("CS1001", "ARTIFICIAL INTELLIGENCE", "R23", 4.0),
            
            # Regular theory subjects
            ("MATH101", "MATHEMATICS-I", "R23", 3.0),
            ("PHY101", "PHYSICS", "R23", 3.0),
            ("CHEM101", "CHEMISTRY", "R23", 3.0),
            ("MGMT101", "PRINCIPLES OF MANAGEMENT", "R23", 3.0),
            
            # Communication subjects
            ("ENG101", "COMMUNICATIVE ENGLISH", "R23", 2.0),
            ("ENG201", "TECHNICAL WRITING", "R23", 2.0),
            ("COMM101", "PROFESSIONAL COMMUNICATION", "R23", 2.0),
            
            # Project and seminar subjects
            ("PROJ101", "PROJECT WORK", "R23", 2.0),
            ("SEM101", "SEMINAR", "R23", 1.0),
            ("THESIS101", "THESIS WORK", "R23", 2.0),
            ("INTERN101", "INTERNSHIP", "R23", 1.0),
            
            # Health and sports
            ("HEALTH101", "HEALTH AND WELLNESS", "R23", 0.5),
            ("SPORTS101", "SPORTS AND GAMES", "R23", 0.5),
            ("YOGA101", "YOGA", "R23", 0.5),
            
            # Regulation-specific testing
            ("R201201", "MATHEMATICS-I", "R20", 4.0),
            ("R191201", "MATHEMATICS-I", "R19", 4.0),
            ("R161201", "MATHEMATICS-I", "R16", 4.0),
            ("R231201", "MATHEMATICS-I", "R23", 3.0),
            
            # Advanced subjects
            ("CS901", "ADVANCED ALGORITHMS", "R23", 4.0),
            ("CS902", "COMPLEX SYSTEMS DESIGN", "R23", 4.0),
            ("CS903", "NETWORK SECURITY", "R23", 4.0),
            ("CS904", "DISTRIBUTED SYSTEMS", "R23", 4.0),
        ]
        
        for code, name, regulation, expected in test_cases:
            try:
                # Test both functions for consistency
                actual_app = get_subject_credits(code, name, regulation)
                actual_tnp = self.tnp_logic.get_subject_credits(code, name, regulation)
                
                self.log_test(f"Credit[APP]: {code} | {name} | {regulation}", expected, actual_app)
                self.log_test(f"Credit[TNP]: {code} | {name} | {regulation}", expected, actual_tnp)
                
                # Ensure both functions return the same result
                self.log_test(f"Consistency: {code}", actual_app, actual_tnp)
                
            except Exception as e:
                logger.error(f"Error testing credits for {code}: {e}")
                self.accuracy_issues.append({
                    'test': f"Credit mapping for {code}",
                    'issue': f"Exception: {str(e)}"
                })
                
    def test_grade_point_mapping(self):
        """Test grade point mapping accuracy across all regulations"""
        logger.info("🧪 Testing Grade Point Mapping...")
        
        regulations = ['R16', 'R19', 'R20', 'R23']
        test_grades = ['S', 'A', 'B', 'C', 'D', 'E', 'F', 'O']
        
        expected_mappings = {
            'R23': {'S': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0},
            'R20': {'O': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0},
            'R19': {'O': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0},
            'R16': {'O': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0},
        }
        
        for regulation in regulations:
            grade_map = self.tnp_logic.get_grade_points_map(regulation)
            expected_map = expected_mappings[regulation]
            
            for grade in test_grades:
                if grade in expected_map:
                    expected = expected_map[grade]
                    actual = grade_map.get(grade, 0)
                    self.log_test(f"Grade[{regulation}]: {grade}", expected, actual)
                    
    def test_percentage_conversion(self):
        """Test percentage to grade conversion"""
        logger.info("🧪 Testing Percentage to Grade Conversion...")
        
        test_cases = [
            # R23 conversions
            (95, 'R23', 'S'),
            (85, 'R23', 'A'),
            (75, 'R23', 'B'),
            (65, 'R23', 'C'),
            (55, 'R23', 'D'),
            (45, 'R23', 'E'),
            (35, 'R23', 'F'),
            
            # Other regulations
            (95, 'R20', 'O'),
            (85, 'R20', 'A'),
            (75, 'R20', 'B'),
            (65, 'R20', 'C'),
            (55, 'R20', 'D'),
            (45, 'R20', 'E'),
            (35, 'R20', 'F'),
        ]
        
        for percentage, regulation, expected in test_cases:
            actual = self.tnp_logic.convert_percentage_to_grade(percentage, regulation)
            self.log_test(f"Percentage[{regulation}]: {percentage}%", expected, actual)
            
    def test_regulation_detection(self):
        """Test regulation detection from student IDs"""
        logger.info("🧪 Testing Regulation Detection...")
        
        test_cases = [
            ('23B81A1260', 'R23'),
            ('22B81A1260', 'R20'),  # 2022 -> R20
            ('21B81A1260', 'R20'),  # 2021 -> R20
            ('20B81A1260', 'R20'),  # 2020 -> R20
            ('19B81A1260', 'R19'),  # 2019 -> R19
            ('18B81A1260', 'R16'),  # 2018 -> R16
            ('17B81A1260', 'R16'),  # 2017 -> R16
            ('16B81A1260', 'R16'),  # 2016 -> R16
            ('invalid_id', 'R20'),  # Invalid should return R20 default
            ('', 'R20'),  # Empty should return R20 default
        ]
        
        for student_id, expected in test_cases:
            actual = self.tnp_logic.detect_regulation(student_id)
            self.log_test(f"Regulation Detection: {student_id}", expected, actual)
            
    def test_cgpa_calculation_precision(self):
        """Test CGPA calculation precision and rounding"""
        logger.info("🧪 Testing CGPA Calculation Precision...")
        
        # Test data with known precise calculations
        test_semesters = [
            {
                'semester': 1,
                'subjects': [
                    {'grade': 'S', 'credits': 4.0},  # 10 * 4 = 40
                    {'grade': 'A', 'credits': 3.0},  # 9 * 3 = 27
                    {'grade': 'B', 'credits': 3.0},  # 8 * 3 = 24
                ]
                # Total: 91 grade points, 10 credits
                # SGPA: 91/10 = 9.1
            },
            {
                'semester': 2,
                'subjects': [
                    {'grade': 'A', 'credits': 4.0},  # 9 * 4 = 36
                    {'grade': 'S', 'credits': 3.0},  # 10 * 3 = 30
                    {'grade': 'A', 'credits': 3.0},  # 9 * 3 = 27
                ]
                # Total: 93 grade points, 10 credits
                # SGPA: 93/10 = 9.3
            }
        ]
        
        # Expected CGPA: (91 + 93) / (10 + 10) = 184/20 = 9.2
        expected_cgpa = 9.2
        
        # Test with dummy data structure
        consolidated_data = []
        for sem_data in test_semesters:
            for subject in sem_data['subjects']:
                consolidated_data.append({
                    'semester': sem_data['semester'],
                    'subject_code': f"TEST{len(consolidated_data)}",
                    'subject_name': f"Test Subject {len(consolidated_data)}",
                    'grade': subject['grade'],
                    'credits': subject['credits']
                })
        
        try:
            cgpa_result = self.tnp_logic.calculate_cgpa_from_consolidated(consolidated_data, 'R23')
            actual_cgpa = cgpa_result.get('cgpa', 0.0)
            
            # Test with tolerance for floating point precision
            tolerance = 0.01
            passed = abs(expected_cgpa - actual_cgpa) <= tolerance
            
            self.log_test("CGPA Precision Test", expected_cgpa, actual_cgpa, passed)
            
        except Exception as e:
            logger.error(f"Error in CGPA calculation test: {e}")
            self.accuracy_issues.append({
                'test': 'CGPA Precision',
                'issue': f"Exception: {str(e)}"
            })
            
    def test_error_handling(self):
        """Test error handling for edge cases"""
        logger.info("🧪 Testing Error Handling...")
        
        # Test invalid inputs that should not crash the system
        error_test_cases = [
            (None, None, None),
            ("", "", ""),
            ("INVALID", "INVALID SUBJECT", "INVALID_REG"),
            (123, 456, 789),  # Non-string inputs
            ("R23!@#$", "MATH$%^&*()", "R23@#$"),  # Special characters
        ]
        
        for code, name, regulation in error_test_cases:
            try:
                # These should not throw exceptions, just return reasonable defaults
                credit_app = get_subject_credits(code, name, regulation)
                credit_tnp = self.tnp_logic.get_subject_credits(code, name, regulation)
                
                # Credits should be reasonable (0-5 range)
                passed_app = 0 <= credit_app <= 5
                passed_tnp = 0 <= credit_tnp <= 5
                
                self.log_test(f"Error Handling[APP]: {code}", "No Exception + Valid Range", f"Credits: {credit_app}", passed_app)
                self.log_test(f"Error Handling[TNP]: {code}", "No Exception + Valid Range", f"Credits: {credit_tnp}", passed_tnp)
                
            except Exception as e:
                self.accuracy_issues.append({
                    'test': f'Error handling for {code}',
                    'issue': f"Unexpected exception: {str(e)}"
                })
                
    def generate_accuracy_report(self):
        """Generate comprehensive accuracy report"""
        logger.info("📊 Generating Final Accuracy Report...")
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result['passed'])
        failed_tests = total_tests - passed_tests
        
        accuracy_percentage = (passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'summary': {
                'total_tests': total_tests,
                'passed_tests': passed_tests,
                'failed_tests': failed_tests,
                'accuracy_percentage': round(accuracy_percentage, 2)
            },
            'test_results': self.test_results,
            'accuracy_issues': self.accuracy_issues,
            'status': 'PRODUCTION_READY' if accuracy_percentage >= 99.0 else 'NEEDS_IMPROVEMENT'
        }
        
        # Save detailed report
        with open('final_accuracy_report.json', 'w') as f:
            json.dump(report, f, indent=2)
            
        return report
        
    def run_all_tests(self):
        """Run all accuracy tests"""
        logger.info("🚀 Starting Final Accuracy Verification...")
        logger.info("=" * 80)
        
        try:
            self.test_enhanced_credit_mapping()
            self.test_grade_point_mapping()
            self.test_percentage_conversion()
            self.test_regulation_detection()
            self.test_cgpa_calculation_precision()
            self.test_error_handling()
            
            report = self.generate_accuracy_report()
            
            logger.info("=" * 80)
            logger.info(f"🎯 FINAL ACCURACY: {report['summary']['accuracy_percentage']}%")
            logger.info(f"✅ Passed Tests: {report['summary']['passed_tests']}")
            logger.info(f"❌ Failed Tests: {report['summary']['failed_tests']}")
            logger.info(f"📊 Total Tests: {report['summary']['total_tests']}")
            logger.info(f"🏆 Status: {report['status']}")
            
            if report['accuracy_issues']:
                logger.warning("⚠️  Remaining Issues:")
                for i, issue in enumerate(report['accuracy_issues'][:10], 1):  # Show first 10
                    logger.warning(f"   {i}. {issue['test']}: {issue['issue']}")
                    
            return report
            
        except Exception as e:
            logger.error(f"Critical error in final verification: {e}")
            logger.error(traceback.format_exc())
            return None

def main():
    """Main execution function"""
    print("🔬 TNP System - Final Accuracy Verification")
    print("=" * 60)
    
    verifier = FinalAccuracyVerifier()
    report = verifier.run_all_tests()
    
    if report:
        accuracy = report['summary']['accuracy_percentage']
        
        if accuracy >= 99.0:
            print("\n🎉 SUCCESS: TNP System is ready for production!")
            print(f"   Achieved {accuracy}% accuracy - Exceeds 99% target!")
        elif accuracy >= 95.0:
            print(f"\n✅ GOOD: TNP System achieves {accuracy}% accuracy")
            print("   Minor improvements recommended for 100% accuracy")
        else:
            print(f"\n⚠️  ATTENTION: TNP System achieves {accuracy}% accuracy")
            print("   Significant improvements needed for production readiness")
            
        print(f"\n📄 Detailed report saved to: final_accuracy_report.json")
        
    return report

if __name__ == "__main__":
    main()
