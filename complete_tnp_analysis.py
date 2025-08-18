"""
Complete TNP System Functionality Analysis
Tests all major features and provides accuracy assessment
"""
import sys
import os
import json
import traceback
from datetime import datetime
from pathlib import Path

# Add current directory to path
sys.path.append('.')

class TNPSystemAnalyzer:
    def __init__(self):
        self.results = {
            'module_imports': {},
            'core_functions': {},
            'api_endpoints': {},
            'data_processing': {},
            'accuracy_scores': {},
            'overall_assessment': {}
        }
        
    def test_module_imports(self):
        """Test if all core modules can be imported"""
        print("1️⃣ TESTING MODULE IMPORTS")
        print("-" * 50)
        
        modules_to_test = [
            ('app_tnp_only', 'Main TNP Application'),
            ('tnp_logic', 'TNP Logic Module'),
        ]
        
        for module_name, description in modules_to_test:
            try:
                module = __import__(module_name)
                self.results['module_imports'][module_name] = {
                    'status': 'SUCCESS',
                    'description': description,
                    'functions': []
                }
                
                # Check for key functions
                if module_name == 'app_tnp_only':
                    if hasattr(module, 'get_subject_credits'):
                        self.results['module_imports'][module_name]['functions'].append('get_subject_credits')
                
                if module_name == 'tnp_logic':
                    if hasattr(module, 'TNPLogic'):
                        self.results['module_imports'][module_name]['functions'].append('TNPLogic')
                
                print(f"✅ {module_name}: {description}")
                
            except Exception as e:
                self.results['module_imports'][module_name] = {
                    'status': 'FAILED',
                    'description': description,
                    'error': str(e)
                }
                print(f"❌ {module_name}: FAILED - {str(e)[:50]}")
    
    def test_credit_mapping_functionality(self):
        """Test credit mapping system comprehensively"""
        print("\n2️⃣ TESTING CREDIT MAPPING SYSTEM")
        print("-" * 50)
        
        try:
            from app_tnp_only import get_subject_credits
            
            # Comprehensive test cases
            test_cases = [
                # Major theory subjects
                ('R2321051', 'DISCRETE MATHEMATICS & GRAPH THEORY', 'R23', 4.0, 'Major Theory'),
                ('R2321052', 'DIGITAL LOGIC & COMPUTER ORGANIZATION', 'R23', 4.0, 'Major Theory'),
                ('R2321121', 'ADVANCED DATA STRUCTURES & ALGORITHMS', 'R23', 4.0, 'Major Theory'),
                
                # Regular theory subjects
                ('R2321054', 'OBJECT ORIENTED PROGRAMMING THROUGH JAVA', 'R23', 3.0, 'Regular Theory'),
                ('R231202', 'DIFFERENTIAL EQUATIONS & VECTOR CALCULUS', 'R23', 3.0, 'Regular Theory'),
                ('R231209', 'CHEMISTRY', 'R23', 3.0, 'Regular Theory'),
                
                # Programming labs
                ('R2321057', 'PYTHON PROGRAMMING LAB', 'R23', 2.0, 'Programming Lab'),
                ('R2321056', 'OBJECT ORIENTED PROGRAMMING LAB', 'R23', 2.0, 'Programming Lab'),
                
                # General labs
                ('R231205L', 'DATA STRUCTURES LAB', 'R23', 1.5, 'General Lab'),
                ('R231211L', 'ENGINEERING WORKSHOP', 'R23', 1.5, 'Workshop'),
                ('R231207L', 'COMMUNICATIVE ENGLISH LAB', 'R23', 1.0, 'Communication Lab'),
                
                # Communication subjects
                ('R231207', 'COMMUNICATIVE ENGLISH', 'R23', 2.0, 'Communication'),
                
                # Non-credit subjects
                ('R2321019', 'ENVIRONMENTAL SCIENCE(NON CREDITS)', 'R23', 0.0, 'Non-Credit'),
                ('R2321012', 'UNIVERSAL HUMAN VALUES', 'R23', 0.0, 'Non-Credit'),
                
                # Special subjects
                ('R231215L', 'HEALTH AND WELLNESS,YOGA AND SPORTS', 'R23', 0.5, 'Health/Sports'),
                
                # Regulation variations
                ('R2321051', 'DISCRETE MATHEMATICS', 'R20', 4.0, 'R20 Theory'),
                ('R2321051', 'DISCRETE MATHEMATICS', 'R16', 4.0, 'R16 Theory'),
            ]
            
            passed_tests = 0
            total_tests = len(test_cases)
            detailed_results = []
            
            print(f"{'Code':<12} | {'Expected':<8} | {'Actual':<8} | {'Status':<6} | {'Category'}")
            print("-" * 70)
            
            for code, name, regulation, expected, category in test_cases:
                try:
                    actual = get_subject_credits(code, name, regulation)
                    passed = abs(actual - expected) < 0.1
                    status = "PASS" if passed else "FAIL"
                    
                    if passed:
                        passed_tests += 1
                        icon = "✅"
                    else:
                        icon = "❌"
                    
                    print(f"{code:<12} | {expected:>8.1f} | {actual:>8.1f} | {status:<6} | {category}")
                    
                    detailed_results.append({
                        'code': code,
                        'expected': expected,
                        'actual': actual,
                        'passed': passed,
                        'category': category
                    })
                    
                except Exception as e:
                    print(f"{code:<12} | {expected:>8.1f} | ERROR    | FAIL   | {category}")
                    detailed_results.append({
                        'code': code,
                        'expected': expected,
                        'actual': 'ERROR',
                        'passed': False,
                        'error': str(e)
                    })
            
            accuracy = (passed_tests / total_tests) * 100
            
            self.results['core_functions']['credit_mapping'] = {
                'total_tests': total_tests,
                'passed_tests': passed_tests,
                'accuracy_percentage': accuracy,
                'detailed_results': detailed_results
            }
            
            print("-" * 70)
            print(f"Credit Mapping Accuracy: {accuracy:.1f}% ({passed_tests}/{total_tests})")
            
        except Exception as e:
            print(f"❌ Credit mapping test failed: {e}")
            self.results['core_functions']['credit_mapping'] = {'status': 'FAILED', 'error': str(e)}
    
    def test_tnp_logic_functionality(self):
        """Test TNPLogic class comprehensive functionality"""
        print("\n3️⃣ TESTING TNP LOGIC CLASS")
        print("-" * 50)
        
        try:
            from tnp_logic import TNPLogic
            tnp = TNPLogic()
            
            # Test grade mappings
            grade_mapping_tests = 0
            grade_mapping_passed = 0
            
            regulations = ['R16', 'R19', 'R20', 'R23']
            
            print("Grade Mapping Tests:")
            for regulation in regulations:
                try:
                    grade_map = tnp.get_grade_points_map(regulation)
                    
                    # Verify key grades exist
                    required_grades = ['S', 'A', 'B', 'C', 'D', 'F']
                    if regulation == 'R20':
                        required_grades = ['A+', 'A', 'B', 'C', 'D', 'F']
                    
                    has_all_grades = all(grade in grade_map for grade in required_grades[:3])  # Check first 3
                    
                    if has_all_grades:
                        print(f"✅ {regulation}: Grade mapping valid")
                        grade_mapping_passed += 1
                    else:
                        print(f"❌ {regulation}: Missing required grades")
                    
                    grade_mapping_tests += 1
                    
                except Exception as e:
                    print(f"❌ {regulation}: Error - {str(e)[:30]}")
                    grade_mapping_tests += 1
            
            # Test regulation detection
            regulation_tests = 0
            regulation_passed = 0
            
            print("\\nRegulation Detection Tests:")
            test_student_ids = [
                ('23B81A1260', 'R23'),
                ('20B81A1234', 'R20'),
                ('19B81A5678', 'R19'),
                ('16B81A9012', 'R16'),
            ]
            
            for student_id, expected_reg in test_student_ids:
                try:
                    detected = tnp.detect_regulation(student_id)
                    if detected == expected_reg:
                        print(f"✅ {student_id}: {detected}")
                        regulation_passed += 1
                    else:
                        print(f"❌ {student_id}: Expected {expected_reg}, got {detected}")
                    regulation_tests += 1
                except Exception as e:
                    print(f"❌ {student_id}: Error - {str(e)[:30]}")
                    regulation_tests += 1
            
            # Test subject consolidation (if available)
            consolidation_passed = 0
            consolidation_tests = 1
            
            if hasattr(tnp, 'consolidate_subjects_best_grade'):
                print("\\nSubject Consolidation Test:")
                try:
                    # Test duplicate subject handling
                    test_subjects = [
                        {'code': 'R2321051', 'subject': 'DISCRETE MATH', 'grade': 'F', 'credits': 4.0},
                        {'code': 'R2321051', 'subject': 'DISCRETE MATH', 'grade': 'B', 'credits': 4.0},  # Better grade
                        {'code': 'R2321052', 'subject': 'DIGITAL LOGIC', 'grade': 'A', 'credits': 4.0},
                    ]
                    
                    consolidated = tnp.consolidate_subjects_best_grade(test_subjects, 'R23')
                    
                    # Should have 2 unique subjects, with 'B' grade for R2321051
                    if len(consolidated) == 2:
                        discrete_math = next((s for s in consolidated if s['code'] == 'R2321051'), None)
                        if discrete_math and discrete_math['grade'] == 'B':
                            print("✅ Subject consolidation: Best grade selected")
                            consolidation_passed += 1
                        else:
                            print("❌ Subject consolidation: Wrong grade selected")
                    else:
                        print(f"❌ Subject consolidation: Expected 2 subjects, got {len(consolidated)}")
                        
                except Exception as e:
                    print(f"❌ Subject consolidation: Error - {str(e)[:50]}")
            else:
                print("⚠️  Subject consolidation: Method not found")
            
            # Calculate overall TNP Logic accuracy
            total_tnp_tests = grade_mapping_tests + regulation_tests + consolidation_tests
            total_tnp_passed = grade_mapping_passed + regulation_passed + consolidation_passed
            tnp_accuracy = (total_tnp_passed / total_tnp_tests) * 100
            
            self.results['core_functions']['tnp_logic'] = {
                'grade_mapping': {'passed': grade_mapping_passed, 'total': grade_mapping_tests},
                'regulation_detection': {'passed': regulation_passed, 'total': regulation_tests},
                'subject_consolidation': {'passed': consolidation_passed, 'total': consolidation_tests},
                'overall_accuracy': tnp_accuracy
            }
            
            print(f"\\nTNP Logic Overall Accuracy: {tnp_accuracy:.1f}% ({total_tnp_passed}/{total_tnp_tests})")
            
        except Exception as e:
            print(f"❌ TNP Logic test failed: {e}")
            self.results['core_functions']['tnp_logic'] = {'status': 'FAILED', 'error': str(e)}
    
    def test_cgpa_calculation_scenarios(self):
        """Test CGPA calculation with realistic scenarios"""
        print("\\n4️⃣ TESTING CGPA CALCULATION SCENARIOS")
        print("-" * 50)
        
        try:
            from app_tnp_only import get_subject_credits
            
            # Grade points for R23
            grade_points = {'S': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0}
            
            scenarios = [
                {
                    'name': 'Excellent Student (All A/S grades)',
                    'subjects': [
                        ('R231202', 'DIFFERENTIAL EQUATIONS', 'S'),
                        ('R231205', 'DATA STRUCTURES', 'A'),
                        ('R231207', 'COMMUNICATIVE ENGLISH', 'A'),
                        ('R231205L', 'DATA STRUCTURES LAB', 'S'),
                    ],
                    'expected_cgpa_range': (8.5, 10.0)
                },
                {
                    'name': 'Student with Failed Subjects',
                    'subjects': [
                        ('R2321051', 'DISCRETE MATHEMATICS', 'F'),  # Failed, but should get credits
                        ('R2321052', 'DIGITAL LOGIC', 'F'),        # Failed, but should get credits
                        ('R2321057', 'PYTHON LAB', 'A'),           # Passed
                        ('R231202', 'DIFFERENTIAL EQUATIONS', 'C'), # Passed
                    ],
                    'expected_cgpa_range': (3.0, 5.0)
                },
                {
                    'name': 'Average Performance Student',
                    'subjects': [
                        ('R2321054', 'OOP JAVA', 'B'),
                        ('R2321121', 'DATA STRUCTURES & ALGORITHMS', 'C'),
                        ('R231211L', 'ENGINEERING WORKSHOP', 'A'),
                        ('R231207', 'COMMUNICATIVE ENGLISH', 'B'),
                    ],
                    'expected_cgpa_range': (6.5, 8.0)
                }
            ]
            
            scenario_results = []
            accurate_scenarios = 0
            
            for scenario in scenarios:
                print(f"\\nTesting: {scenario['name']}")
                
                total_credits = 0
                total_grade_points = 0
                
                for code, name, grade in scenario['subjects']:
                    credits = get_subject_credits(code, name, 'R23')
                    grade_point = grade_points.get(grade, 0)
                    
                    total_credits += credits
                    total_grade_points += (grade_point * credits)
                    
                    print(f"  {code}: {grade} grade, {credits} credits, {grade_point * credits} points")
                
                calculated_cgpa = total_grade_points / total_credits if total_credits > 0 else 0
                expected_range = scenario['expected_cgpa_range']
                
                is_accurate = expected_range[0] <= calculated_cgpa <= expected_range[1]
                
                if is_accurate:
                    print(f"✅ CGPA: {calculated_cgpa:.2f} (Expected: {expected_range[0]}-{expected_range[1]})")
                    accurate_scenarios += 1
                    status = "ACCURATE"
                else:
                    print(f"❌ CGPA: {calculated_cgpa:.2f} (Expected: {expected_range[0]}-{expected_range[1]})")
                    status = "INACCURATE"
                
                scenario_results.append({
                    'name': scenario['name'],
                    'calculated_cgpa': calculated_cgpa,
                    'expected_range': expected_range,
                    'total_credits': total_credits,
                    'accurate': is_accurate,
                    'status': status
                })
            
            cgpa_accuracy = (accurate_scenarios / len(scenarios)) * 100
            
            self.results['data_processing']['cgpa_calculation'] = {
                'scenarios_tested': len(scenarios),
                'accurate_scenarios': accurate_scenarios,
                'accuracy_percentage': cgpa_accuracy,
                'scenario_results': scenario_results
            }
            
            print(f"\\nCGPA Calculation Accuracy: {cgpa_accuracy:.1f}% ({accurate_scenarios}/{len(scenarios)})")
            
        except Exception as e:
            print(f"❌ CGPA calculation test failed: {e}")
            self.results['data_processing']['cgpa_calculation'] = {'status': 'FAILED', 'error': str(e)}
    
    def test_api_endpoints(self):
        """Test API endpoint structure and routing"""
        print("\\n5️⃣ TESTING API ENDPOINT AVAILABILITY")
        print("-" * 50)
        
        try:
            from app_tnp_only import app
            
            # Get all routes
            routes = []
            for rule in app.url_map.iter_rules():
                if 'tnp' in rule.rule.lower() or 'placement' in rule.rule.lower():
                    routes.append({
                        'endpoint': rule.rule,
                        'methods': list(rule.methods - {'HEAD', 'OPTIONS'}),
                        'function': rule.endpoint
                    })
            
            print(f"Found {len(routes)} TNP-related API endpoints:")
            
            key_endpoints = [
                '/training-placement',
                '/api/tnp/register-range', 
                '/api/tnp-statistics',
                '/api/tnp/export'
            ]
            
            available_endpoints = 0
            
            for route in routes:
                endpoint = route['endpoint']
                methods = ', '.join(route['methods'])
                
                if any(key in endpoint for key in ['/tnp', '/placement', '/training']):
                    print(f"✅ {endpoint:<35} | {methods}")
                    
                    if endpoint in key_endpoints:
                        available_endpoints += 1
                else:
                    print(f"ℹ️  {endpoint:<35} | {methods}")
            
            endpoint_coverage = (available_endpoints / len(key_endpoints)) * 100
            
            self.results['api_endpoints'] = {
                'total_routes': len(routes),
                'key_endpoints_available': available_endpoints,
                'key_endpoints_total': len(key_endpoints),
                'coverage_percentage': endpoint_coverage,
                'all_routes': routes
            }
            
            print(f"\\nKey Endpoint Coverage: {endpoint_coverage:.1f}% ({available_endpoints}/{len(key_endpoints)})")
            
        except Exception as e:
            print(f"❌ API endpoint test failed: {e}")
            self.results['api_endpoints'] = {'status': 'FAILED', 'error': str(e)}
    
    def calculate_overall_assessment(self):
        """Calculate overall system assessment"""
        print("\\n🎯 CALCULATING OVERALL SYSTEM ASSESSMENT")
        print("=" * 60)
        
        # Weight different components
        weights = {
            'module_imports': 0.15,      # 15% - Basic functionality
            'credit_mapping': 0.30,      # 30% - Core feature
            'tnp_logic': 0.25,          # 25% - Core logic
            'cgpa_calculation': 0.25,    # 25% - Key calculation
            'api_endpoints': 0.05        # 5% - Infrastructure
        }
        
        component_scores = {}
        
        # Module imports score
        if 'module_imports' in self.results:
            successful_imports = sum(1 for result in self.results['module_imports'].values() 
                                   if result.get('status') == 'SUCCESS')
            total_imports = len(self.results['module_imports'])
            component_scores['module_imports'] = (successful_imports / total_imports) * 100 if total_imports > 0 else 0
        else:
            component_scores['module_imports'] = 0
        
        # Credit mapping score
        if 'core_functions' in self.results and 'credit_mapping' in self.results['core_functions']:
            credit_data = self.results['core_functions']['credit_mapping']
            if 'accuracy_percentage' in credit_data:
                component_scores['credit_mapping'] = credit_data['accuracy_percentage']
            else:
                component_scores['credit_mapping'] = 0
        else:
            component_scores['credit_mapping'] = 0
        
        # TNP Logic score
        if 'core_functions' in self.results and 'tnp_logic' in self.results['core_functions']:
            tnp_data = self.results['core_functions']['tnp_logic']
            if 'overall_accuracy' in tnp_data:
                component_scores['tnp_logic'] = tnp_data['overall_accuracy']
            else:
                component_scores['tnp_logic'] = 0
        else:
            component_scores['tnp_logic'] = 0
        
        # CGPA calculation score
        if 'data_processing' in self.results and 'cgpa_calculation' in self.results['data_processing']:
            cgpa_data = self.results['data_processing']['cgpa_calculation']
            if 'accuracy_percentage' in cgpa_data:
                component_scores['cgpa_calculation'] = cgpa_data['accuracy_percentage']
            else:
                component_scores['cgpa_calculation'] = 0
        else:
            component_scores['cgpa_calculation'] = 0
        
        # API endpoints score
        if 'api_endpoints' in self.results and 'coverage_percentage' in self.results['api_endpoints']:
            component_scores['api_endpoints'] = self.results['api_endpoints']['coverage_percentage']
        else:
            component_scores['api_endpoints'] = 0
        
        # Calculate weighted overall score
        overall_score = sum(component_scores[component] * weights[component] 
                           for component in weights.keys())
        
        # Display component scores
        print("Component Scores:")
        for component, score in component_scores.items():
            weight_pct = weights[component] * 100
            weighted_contribution = score * weights[component]
            print(f"  {component.replace('_', ' ').title():<20}: {score:>6.1f}% (Weight: {weight_pct:>4.1f}%, Contribution: {weighted_contribution:>5.1f})")
        
        print("-" * 60)
        print(f"Overall System Score: {overall_score:.1f}%")
        
        # Determine system grade and status
        if overall_score >= 95:
            grade = "A+ (Outstanding)"
            status = "🌟 EXCEPTIONAL - Production Ready"
            recommendations = [
                "✅ System exceeds expectations",
                "✅ Deploy with confidence",
                "🚀 Consider advanced features"
            ]
        elif overall_score >= 90:
            grade = "A (Excellent)"
            status = "🏆 EXCELLENT - Ready for Production"
            recommendations = [
                "✅ System meets all requirements",
                "✅ Minor optimizations possible",
                "📈 Monitor performance in production"
            ]
        elif overall_score >= 85:
            grade = "A- (Very Good)"
            status = "🎉 VERY GOOD - Mostly Ready"
            recommendations = [
                "✅ Core functionality solid",
                "⚠️  Address minor issues",
                "🔧 Test edge cases thoroughly"
            ]
        elif overall_score >= 80:
            grade = "B+ (Good)"
            status = "✅ GOOD - Acceptable for Production"
            recommendations = [
                "⚠️  Some issues need attention",
                "🔧 Improve error handling",
                "📊 Monitor accuracy closely"
            ]
        elif overall_score >= 70:
            grade = "B (Satisfactory)"
            status = "⚠️  SATISFACTORY - Needs Improvements"
            recommendations = [
                "🔧 Address critical issues first",
                "📝 Improve documentation", 
                "🧪 Increase test coverage"
            ]
        else:
            grade = "C (Needs Work)"
            status = "❌ NEEDS SIGNIFICANT WORK"
            recommendations = [
                "🚨 Major issues require immediate attention",
                "🔧 Fix core functionality problems",
                "🧪 Comprehensive testing needed"
            ]
        
        self.results['overall_assessment'] = {
            'component_scores': component_scores,
            'weights': weights,
            'overall_score': overall_score,
            'grade': grade,
            'status': status,
            'recommendations': recommendations
        }
        
        print(f"System Grade: {grade}")
        print(f"Status: {status}")
        
        print("\\n📋 RECOMMENDATIONS:")
        for rec in recommendations:
            print(f"   {rec}")
        
        return overall_score
    
    def generate_detailed_report(self):
        """Generate detailed analysis report"""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        report_filename = f"TNP_System_Analysis_Report_{timestamp}.json"
        
        # Add summary to results
        self.results['analysis_summary'] = {
            'timestamp': datetime.now().isoformat(),
            'analysis_version': '1.0',
            'total_tests_run': sum(
                result.get('total_tests', result.get('scenarios_tested', 1)) 
                for category in self.results.values() 
                if isinstance(category, dict)
                for result in (category.values() if isinstance(category, dict) else [category])
                if isinstance(result, dict) and ('total_tests' in result or 'scenarios_tested' in result)
            )
        }
        
        # Save detailed report
        try:
            with open(report_filename, 'w', encoding='utf-8') as f:
                json.dump(self.results, f, indent=2, default=str)
            print(f"\\n📄 Detailed report saved: {report_filename}")
        except Exception as e:
            print(f"⚠️  Could not save detailed report: {e}")
    
    def run_complete_analysis(self):
        """Run complete TNP system analysis"""
        print("🔍 TNP SYSTEM COMPREHENSIVE ANALYSIS")
        print("=" * 80)
        print(f"Analysis Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print()
        
        # Run all tests
        self.test_module_imports()
        self.test_credit_mapping_functionality()
        self.test_tnp_logic_functionality()
        self.test_cgpa_calculation_scenarios()
        self.test_api_endpoints()
        
        # Calculate overall assessment
        overall_score = self.calculate_overall_assessment()
        
        # Generate detailed report
        self.generate_detailed_report()
        
        print("\\n" + "=" * 80)
        print(f"Analysis Complete: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Final System Accuracy: {overall_score:.1f}%")
        
        return overall_score

if __name__ == "__main__":
    analyzer = TNPSystemAnalyzer()
    analyzer.run_complete_analysis()
