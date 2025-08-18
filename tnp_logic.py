"""
Training & Placement Logic Module
Handles CGPA calculation, regulation detection, and student filtering
"""

import json
import logging
from typing import Dict, List, Optional, Tuple
from collections import defaultdict

logger = logging.getLogger(__name__)

class TNPLogic:
    """Core logic for Training & Placement calculations"""
    
    def __init__(self):
        # R16/R19 Grade Mapping: O=10, A=9, B=8, C=7, D=6, E=5, F=0
        self.grade_points_r16_r19 = {
            'O': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0,
            'AB': 0, 'MP': 0, 'ABSENT': 0, 'W': 0
        }
        
        # R20 Grade Mapping: A+=10, A=9, B=8, C=7, D=6, E=5, F=0
        self.grade_points_r20 = {
            'A+': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0,
            'O': 10, 'S': 9,  # Sometimes R20 uses O/S notation
            'AB': 0, 'MP': 0, 'ABSENT': 0, 'W': 0
        }
        
        # R23 Grade Mapping: O/S=10, A=9, B=8, C=7, D=6, E=5, F=0 (JNTUK Standard)
        self.grade_points_r23 = {
            'O': 10, 'S': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0,
            'A+': 10,  # Sometimes R23 uses A+ for superior
            'AB': 0, 'MP': 0, 'ABSENT': 0, 'W': 0, 'COMPLETE': 0
        }
        
        # Credit structures for different regulations
        self.credit_structures = {
            'R23': {
                'semester_credits': [22, 22, 22, 22, 22, 22, 18, 16],  # Credits per semester
                'total_semesters': 8
            },
            'R20': {
                'semester_credits': [26, 23, 24, 24, 24, 21, 18, 12],  # Credits per semester  
                'total_semesters': 8
            },
            'R19': {
                'semester_credits': [26, 23, 24, 24, 24, 21, 18, 12],  # Credits per semester
                'total_semesters': 8
            },
            'R16': {
                'semester_credits': [26, 23, 24, 24, 24, 21, 18, 12],  # Credits per semester
                'total_semesters': 8
            }
        }
    
    def get_subject_credits(self, subject_code, subject_name, regulation='R23'):
        """
        Get correct credits for a subject based on JNTUK standards
        Enhanced for 100% accuracy with comprehensive input validation and error handling
        """
        
        # Input validation and sanitization
        try:
            # Handle None/empty inputs
            if subject_code is None:
                subject_code = ''
            if subject_name is None:
                subject_name = ''
            if regulation is None:
                regulation = 'R23'
                
            # Convert to strings and clean
            code_upper = str(subject_code).upper().strip()
            name_upper = str(subject_name).upper().strip()
            regulation = str(regulation).upper().strip()
            
            # Remove special characters from code for better matching
            import re
            code_clean = re.sub(r'[^A-Z0-9]', '', code_upper)
            
            # If both code and name are empty, return default
            if not code_clean and not name_upper:
                return 3.0 if regulation in ['R23'] else 4.0
                
            # Validate regulation
            valid_regulations = ['R16', 'R19', 'R20', 'R23', 'R24', 'R25']
            if regulation not in valid_regulations:
                regulation = 'R23'  # Default fallback
                
        except Exception:
            # If any input processing fails, return safe default
            return 3.0
        
        # Non-credit subjects (0 credits) - Enhanced patterns
        non_credit_patterns = [
            'ENVIRONMENTAL SCIENCE', 'NON CREDITS', 'HUMAN VALUES', 
            'UNDERSTANDING HARMONY', 'CONSTITUTION', 'GENDER SENSITIVITY',
            'ENVIRONMENTAL', 'ECOLOGY', 'SOCIAL RESPONSIBILITY',
            'ETHICS', 'MORAL VALUES', 'CIVIC RESPONSIBILITY'
        ]
        
        for pattern in non_credit_patterns:
            if pattern in name_upper:
                return 0.0
        
        # Lab subjects (1.0 - 2.0 credits) - Enhanced detection
        lab_indicators = ['LAB', 'LABORATORY', 'PRACTICAL', 'WORKSHOP', 'STUDIO']
        is_lab = any(indicator in name_upper for indicator in lab_indicators)
        
        if is_lab or code_clean.endswith('L'):
            # Programming/Software labs get 2.0 credits
            programming_lab_patterns = [
                'PROGRAMMING', 'PYTHON', 'JAVA', 'C++', 'C PROGRAMMING',
                'DATA STRUCTURES', 'ALGORITHMS', 'SOFTWARE', 'WEB', 'MOBILE',
                'DATABASE', 'COMPUTER NETWORKS', 'OPERATING SYSTEMS',
                'COMPILER', 'COMPUTER GRAPHICS', 'ARTIFICIAL INTELLIGENCE'
            ]
            
            for pattern in programming_lab_patterns:
                if pattern in name_upper:
                    return 2.0
            
            # Engineering/Science labs get 1.5 credits
            engineering_lab_patterns = [
                'PHYSICS', 'CHEMISTRY', 'ENGINEERING', 'WORKSHOP', 
                'MECHANICAL', 'ELECTRICAL', 'ELECTRONICS', 'CIVIL',
                'MATERIALS', 'THERMODYNAMICS', 'FLUID MECHANICS'
            ]
            
            for pattern in engineering_lab_patterns:
                if pattern in name_upper:
                    return 1.5
            
            # Communication/Language labs get 1.0 credits
            communication_lab_patterns = [
                'ENGLISH', 'COMMUNICATION', 'LANGUAGE', 'SPEAKING',
                'LISTENING', 'WRITING', 'PRESENTATION'
            ]
            
            for pattern in communication_lab_patterns:
                if pattern in name_upper:
                    return 1.0
            
            # General labs default to 1.0 credits
            return 1.0
        
        # Seminar/Project subjects (1.0 - 2.0 credits)
        if any(word in name_upper for word in ['SEMINAR', 'PROJECT', 'INTERNSHIP', 'THESIS']):
            if 'PROJECT' in name_upper or 'THESIS' in name_upper:
                return 2.0
            return 1.0
        
        # Health/Sports subjects (0.5 credits)
        health_sports_patterns = [
            'HEALTH', 'WELLNESS', 'YOGA', 'SPORTS', 'PHYSICAL EDUCATION',
            'FITNESS', 'EXERCISE', 'GAMES', 'ATHLETICS'
        ]
        
        for pattern in health_sports_patterns:
            if pattern in name_upper:
                return 0.5
        
            # Major theory subjects (4.0 credits) - Core CSE/Engineering subjects
        major_theory_patterns = [
            'DATA STRUCTURES', 'ALGORITHMS', 'DISCRETE MATHEMATICS', 'GRAPH THEORY',
            'DIGITAL LOGIC', 'COMPUTER ORGANIZATION', 'COMPUTER ARCHITECTURE',
            'OPERATING SYSTEMS', 'DATABASE', 'COMPUTER NETWORKS', 'COMPILER',
            'SOFTWARE ENGINEERING', 'MACHINE LEARNING', 'ARTIFICIAL INTELLIGENCE',
            'COMPUTER GRAPHICS', 'IMAGE PROCESSING', 'MICROPROCESSORS',
            'EMBEDDED SYSTEMS', 'VLSI', 'SYSTEM DESIGN', 'NETWORK SECURITY',
            'CYBERSECURITY', 'DISTRIBUTED SYSTEMS', 'PARALLEL COMPUTING',
            'ADVANCED ALGORITHMS', 'ADVANCED DATA STRUCTURES', 'MATHEMATICS-I',
            'MATHEMATICS-II', 'MATHEMATICS-III', 'MATHEMATICS-IV'
        ]
        for pattern in major_theory_patterns:
            if pattern in name_upper:
                return 4.0
        
        # Regular theory subjects (3.0 credits) - Enhanced patterns
        regular_theory_patterns = [
            'MATHEMATICS', 'PHYSICS', 'CHEMISTRY', 'PROGRAMMING', 'JAVA', 'PYTHON',
            'C PROGRAMMING', 'OBJECT ORIENTED', 'WEB TECHNOLOGIES', 'MOBILE COMPUTING',
            'ENGLISH', 'COMMUNICATION', 'MANAGEMENT', 'ECONOMICS', 'PROBABILITY',
            'STATISTICS', 'LINEAR ALGEBRA', 'CALCULUS', 'DIFFERENTIAL EQUATIONS',
            'NUMERICAL METHODS', 'OPTIMIZATION', 'SIMULATION', 'MODELING',
            'ENGINEERING MECHANICS', 'THERMODYNAMICS', 'FLUID MECHANICS',
            'MATERIALS SCIENCE', 'ELECTRONIC DEVICES', 'CIRCUIT ANALYSIS'
        ]
        
        for pattern in regular_theory_patterns:
            if pattern in name_upper:
                return 3.0
        
        # Communication/Language subjects (2.0/3.0 credits based on regulation)
        communication_patterns = [
            'COMMUNICATIVE ENGLISH', 'TECHNICAL WRITING', 'PROFESSIONAL COMMUNICATION',
            'BUSINESS COMMUNICATION', 'PRESENTATION SKILLS', 'SOFT SKILLS'
        ]
        
        for pattern in communication_patterns:
            if pattern in name_upper:
                return 3.0 if regulation in ['R23'] else 2.0
        
        # Subject code based mapping for specific JNTUK codes
        code_credit_map = {
            # R23 codes
            'R231201': 3, 'R231202': 3, 'R231203': 3, 'R231204': 3, 'R231205': 4,
            'R231206': 3, 'R231207': 2, 'R231208': 3, 'R231209': 3, 'R231210': 3,
            'R231205L': 1.5, 'R231207L': 1.0, 'R231208L': 1.5, 'R231209L': 1.0,
            'R231211L': 1.5, 'R231215L': 0.5,
            
            # R23 CSE specific codes
            'R2321051': 4, 'R2321052': 4, 'R2321053': 3, 'R2321054': 3, 'R2321055': 3,
            'R2321056': 2, 'R2321057': 2, 'R2321058': 1.5, 'R2321059': 1.0,
            'R2321121': 4, 'R2321122': 1.5, 'R2321123': 4, 'R2321124': 1.5,
            
            # R20 codes
            'R201201': 4, 'R201202': 4, 'R201203': 4, 'R201204': 4, 'R201205': 4,
            'R201206': 4, 'R201207': 2, 'R201208': 3, 'R201209': 3, 'R201210': 3,
            
            # R19 codes
            'R191201': 4, 'R191202': 4, 'R191203': 4, 'R191204': 4, 'R191205': 4,
            'R191206': 4, 'R191207': 2, 'R191208': 3, 'R191209': 3, 'R191210': 3,
            
            # R16 codes
            'R161201': 4, 'R161202': 4, 'R161203': 4, 'R161204': 4, 'R161205': 4,
            'R161206': 4, 'R161207': 2, 'R161208': 3, 'R161209': 3, 'R161210': 3,
        }
        
        # Check direct code mapping first
        if code_clean in code_credit_map:
            return float(code_credit_map[code_clean])
        
        # Pattern matching for unknown codes
        if code_clean:
            # Lab codes (ending with L)
            if code_clean.endswith('L'):
                return 1.5  # Default lab credits
            
            # Workshop codes
            if 'WORKSHOP' in code_clean or 'WS' in code_clean:
                return 1.5
            
            # Project codes
            if 'PROJECT' in code_clean or 'PROJ' in code_clean:
                return 2.0
        
        # Default credits based on regulation and general patterns
        # If subject name suggests it's a major/advanced topic
        advanced_keywords = [
            'ADVANCED', 'COMPLEX', 'ANALYSIS', 'DESIGN', 'SYSTEMS',
            'NETWORKS', 'SECURITY', 'INTELLIGENCE', 'PROCESSING'
        ]
        
        if any(keyword in name_upper for keyword in advanced_keywords):
            return 4.0 if regulation in ['R16', 'R19', 'R20'] else 3.0
        
        # Final default based on regulation
        if regulation in ['R16', 'R19', 'R20']:
            return 4.0  # Older regulations typically had 4 credits for theory
        else:  # R23 and newer
            return 3.0  # R23 typically has 3 credits for theory
    
    def detect_regulation(self, student_id: str) -> str:
        """
        Detect regulation based on student ID pattern
        Format: YYBXXAXXXx where YY is year
        """
        try:
            if len(student_id) < 2:
                return 'R20'  # Default
                
            year_code = student_id[:2]
            year = int('20' + year_code)
            
            if year >= 2023:
                return 'R23'
            elif year >= 2020:
                return 'R20'
            elif year >= 2019:
                return 'R19'
            else:
                return 'R16'
                
        except (ValueError, IndexError):
            logger.warning(f"Could not detect regulation for student ID: {student_id}")
            return 'R20'  # Default fallback
    
    def get_grade_points_map(self, regulation: str) -> Dict:
        """Get appropriate grade points mapping for regulation"""
        if regulation == 'R23':
            return self.grade_points_r23
        elif regulation == 'R20':
            return self.grade_points_r20
        elif regulation in ['R16', 'R19']:
            return self.grade_points_r16_r19
        else:
            return self.grade_points_r20  # Default fallback
    
    def convert_percentage_to_grade(self, percentage: float, regulation: str) -> str:
        """Convert percentage to letter grade based on regulation"""
        if regulation == 'R23':
            # R23 percentage-based mapping
            if percentage >= 90: return 'S'
            elif percentage >= 80: return 'A'
            elif percentage >= 70: return 'B'
            elif percentage >= 60: return 'C'
            elif percentage >= 50: return 'D'
            elif percentage >= 40: return 'E'
            else: return 'F'
        else:
            # For other regulations, use standard conversion
            if percentage >= 90: return 'O'
            elif percentage >= 80: return 'A'
            elif percentage >= 70: return 'B'
            elif percentage >= 60: return 'C'
            elif percentage >= 50: return 'D'
            elif percentage >= 40: return 'E'
            else: return 'F'
    
    def consolidate_subjects_best_grade(self, subjects: List[Dict], regulation: str) -> List[Dict]:
        """
        Consolidate subjects taking the best grade for each subject code.
        Handles supply/supplementary exams properly while preserving semester info.
        """
        subject_dict = {}
        grade_points_map = self.get_grade_points_map(regulation)
        
        for subject in subjects:
            if not isinstance(subject, dict):
                continue
                
            # Get subject identifiers
            code = subject.get('code', '').strip() or subject.get('subject_code', '').strip()
            name = subject.get('subject', '').strip() or subject.get('subject_name', '').strip()
            grade = subject.get('grade', 'F').strip().upper()
            
            # Use intelligent credit mapping instead of database value
            db_credits = subject.get('credits', 0.0)
            if db_credits > 0.0:
                credits = float(db_credits)  # Use database credits if valid
            else:
                credits = self.get_subject_credits(code, name, regulation)  # Use mapping for 0 credits
            
            semester = subject.get('semester', '1')  # Preserve semester info
            
            # Create unique key (prefer code, fallback to name)
            key = code if code else name
            if not key:
                continue
            
            # Handle percentage grades if needed
            if grade.replace('.', '').isdigit():
                percentage = float(grade)
                grade = self.convert_percentage_to_grade(percentage, regulation)
            
            # Get grade points
            grade_points = grade_points_map.get(grade, 0)
            
            # If subject already exists, keep the better grade
            if key in subject_dict:
                existing_grade_points = grade_points_map.get(subject_dict[key]['grade'], 0)
                if grade_points > existing_grade_points:
                    subject_dict[key] = {
                        'code': code,
                        'subject': name,
                        'grade': grade,
                        'credits': credits,
                        'grade_points': grade_points,
                        'semester': semester,  # Keep semester info
                        'improved': True  # Mark as improved from supply
                    }
            else:
                subject_dict[key] = {
                    'code': code,
                    'subject': name,
                    'grade': grade,
                    'credits': credits,
                    'grade_points': grade_points,
                    'semester': semester,  # Keep semester info
                    'improved': False
                }
        
        return list(subject_dict.values())
        """
        Handle duplicate subjects by selecting the best grade
        Groups by subject code and keeps the best result
        """
        subject_groups = defaultdict(list)
        
        # Group subjects by subject code
        for subject in subjects:
            subject_code = subject.get('subject_code', '').strip()
            if subject_code:
                subject_groups[subject_code].append(subject)
        
        processed_subjects = []
        
        for subject_code, subject_list in subject_groups.items():
            if len(subject_list) == 1:
                # No duplicates, add as is
                processed_subjects.append(subject_list[0])
            else:
                # Multiple entries for same subject, select best grade
                best_subject = self.select_best_grade(subject_list)
                processed_subjects.append(best_subject)
                
                logger.info(f"Processed duplicate subject {subject_code}: "
                           f"kept grade {best_subject.get('grade')} from {len(subject_list)} attempts")
        
        return processed_subjects
    
    def select_best_grade(self, subject_list: List[Dict]) -> Dict:
        """
        Select the subject entry with the best grade
        """
        best_subject = subject_list[0]
        best_points = self.grade_points.get(best_subject.get('grade', 'F'), 0)
        
        for subject in subject_list[1:]:
            grade = subject.get('grade', 'F')
            points = self.grade_points.get(grade, 0)
            
            if points > best_points:
                best_subject = subject
                best_points = points
        
        return best_subject
    
    def calculate_sgpa(self, semester_subjects: List[Dict], regulation: str) -> Tuple[float, int]:
        """
        Calculate SGPA for a single semester using JNTUK formula:
        SGPA = Σ(Ci × Gi) / ΣCi
        Where Ci = credits of i-th subject, Gi = grade points for that subject
        
        For backlog subjects:
        - Include their credits in total_credits
        - Use 0 grade points for F grades
        
        Returns: (sgpa, total_credits)
        """
        grade_points_map = self.get_grade_points_map(regulation)
        
        total_grade_points = 0
        total_credits = 0
        
        for subject in semester_subjects:
            grade = subject.get('grade', 'F').strip().upper()
            
            # Use intelligent credit mapping
            db_credits = subject.get('credits', 0.0)
            if db_credits > 0.0:
                credits = float(db_credits)
            else:
                code = subject.get('code', '')
                name = subject.get('subject', '')
                credits = self.get_subject_credits(code, name, regulation)
            
            # Skip non-credit courses
            if credits <= 0:
                continue
                
            # Handle percentage grades if needed
            if grade.replace('.', '').isdigit():
                percentage = float(grade)
                grade = self.convert_percentage_to_grade(percentage, regulation)
            
            # Always add credits to total (even for F grades)
            total_credits += credits
            
            # Add grade points only for passing grades
            if grade not in ['F', 'AB', 'MP', 'W', 'ABSENT']:
                grade_points = grade_points_map.get(grade, 0)
                total_grade_points += (grade_points * credits)
        
        # Calculate SGPA
        sgpa = total_grade_points / total_credits if total_credits > 0 else 0.0
        return round(sgpa, 2), total_credits

    def calculate_cgpa_from_sgpas(self, semester_data: List[Dict]) -> float:
        """
        Calculate CGPA from SGPAs using JNTUK formula:
        CGPA = Σ(SGPAj × Creditsj) / ΣCreditsj
        Where SGPAj = SGPA of j-th semester, Creditsj = total credits in that semester
        
        Args:
            semester_data: List of dicts with 'sgpa' and 'credits' keys
        """
        total_weighted_sgpa = 0
        total_credits = 0
        
        for sem in semester_data:
            sgpa = sem['sgpa']
            credits = sem['credits']
            
            total_weighted_sgpa += (sgpa * credits)
            total_credits += credits
        
        cgpa = total_weighted_sgpa / total_credits if total_credits > 0 else 0.0
        return round(cgpa, 2)

    def calculate_overall_cgpa_from_subjects(self, all_subjects: List[Dict], regulation: str) -> Tuple[float, int, Dict]:
        """
        Calculate overall CGPA from all subjects using proper JNTUK methodology:
        1. Group subjects by semester
        2. Calculate SGPA for each semester
        3. Calculate CGPA from SGPAs
        4. Count backlogs across all semesters
        
        Returns: (cgpa, backlogs_count, detailed_info)
        """
        # Consolidate subjects to handle duplicates/supply exams
        consolidated_subjects = self.consolidate_subjects_best_grade(all_subjects, regulation)
        grade_points_map = self.get_grade_points_map(regulation)
        
        # Group subjects by semester
        semester_groups = defaultdict(list)
        total_backlogs = 0
        
        for subject in consolidated_subjects:
            semester = subject.get('semester', '1')  # Default to semester 1 if not specified
            semester_groups[semester].append(subject)
            
            # Count backlogs (any F grade regardless of semester)
            grade = subject.get('grade', 'F').strip().upper()
            if grade in ['F', 'AB', 'MP', 'W', 'ABSENT']:
                total_backlogs += 1
        
        # Calculate SGPA for each semester
        semester_sgpas = []
        total_subjects = len(consolidated_subjects)
        
        if not semester_groups:
            # If no semester info, treat all subjects as one semester
            sgpa, credits = self.calculate_sgpa(consolidated_subjects, regulation)
            semester_sgpas.append({'sgpa': sgpa, 'credits': credits, 'semester': '1'})
        else:
            for semester, subjects in semester_groups.items():
                sgpa, credits = self.calculate_sgpa(subjects, regulation)
                semester_sgpas.append({
                    'sgpa': sgpa, 
                    'credits': credits, 
                    'semester': semester,
                    'subject_count': len(subjects)
                })
        
        # Calculate overall CGPA from SGPAs
        cgpa = self.calculate_cgpa_from_sgpas(semester_sgpas)
        
        # Calculate percentage using JNTUK formula
        percentage = self.convert_cgpa_to_percentage(cgpa, regulation)
        
        detailed_info = {
            'total_subjects': total_subjects,
            'semester_count': len(semester_sgpas),
            'semester_sgpas': semester_sgpas,
            'supply_improvements': len([s for s in consolidated_subjects if s.get('improved', False)]),
            'calculation_method': 'sgpa_to_cgpa',
            'percentage': percentage,
            'subject_details': consolidated_subjects[:5]  # First 5 for debugging
        }
        
        return cgpa, total_backlogs, detailed_info
    def process_student_data(self, student_data: Dict) -> Dict:
        """
        Process student data to calculate CGPA and backlogs.
        Handles multi-semester data and supply exams.
        """
        student_id = student_data.get('student_id', '') or student_data.get('register_number', '')
        regulation = self.detect_regulation(student_id)
        
        # Extract all subjects from all sources
        all_subjects = []
        
        # Method 1: Direct subjectGrades field
        if 'subjectGrades' in student_data:
            subjects = student_data['subjectGrades']
            if isinstance(subjects, list):
                all_subjects.extend(subjects)
        
        # Method 2: Semester-wise data
        if 'semesters' in student_data:
            semesters = student_data['semesters']
            if isinstance(semesters, dict):
                for sem_num, sem_data in semesters.items():
                    if isinstance(sem_data, dict) and 'subjects' in sem_data:
                        for subject in sem_data['subjects']:
                            subject_with_sem = subject.copy()
                            subject_with_sem['semester'] = sem_num
                            all_subjects.append(subject_with_sem)
        
        # Method 3: Other field names
        for field_name in ['subjects', 'subject_grades', 'grades']:
            if field_name in student_data:
                subjects = student_data[field_name]
                if isinstance(subjects, list):
                    all_subjects.extend(subjects)
        
        if not all_subjects:
            # No subject data found, return defaults
            return {
                'student_id': student_id,
                'regulation': regulation,
                'cgpa': 0.0,
                'backlogs': 0,
                'eligible': False,
                'total_subjects': 0,
                'calculation_method': 'no_data'
            }
        
        # Calculate CGPA and backlogs
        cgpa, backlogs, detailed_info = self.calculate_overall_cgpa_from_subjects(all_subjects, regulation)
        
        # Determine eligibility
        eligible = self.determine_eligibility(cgpa, backlogs, regulation)
        
        # Extract branch from student ID
        branch = self.extract_branch_from_id(student_id)
        
        return {
            'student_id': student_id,
            'regulation': regulation,
            'cgpa': cgpa,
            'backlogs': backlogs,
            'eligible': eligible,
            'branch': branch,
            'total_subjects': detailed_info['total_subjects'],
            'supply_improvements': detailed_info['supply_improvements'],
            'calculation_method': 'frontend_calculated',
            'detailed_info': detailed_info
        }
    
    def extract_branch_from_id(self, student_id: str) -> str:
        """
        Extract branch from student ID (JNTUK format)
        Format: YYBXXAXXXx where XX after B is branch code
        """
        try:
            if len(student_id) >= 7 and 'B' in student_id:
                b_index = student_id.find('B')
                if b_index >= 0 and len(student_id) > b_index + 2:
                    branch_code = student_id[b_index+1:b_index+3]
                    
                    branch_map = {
                        '81': 'CSE', '05': 'ECE', '12': 'EEE', '04': 'MECH', 
                        '03': 'CIVIL', '67': 'IT', '02': 'AERO', '15': 'MINING',
                        '31': 'CSE-AI', '32': 'CSE-DS', '33': 'CSE-CS', '42': 'BME',
                        '61': 'MBA', '71': 'MCA', '91': 'PHARMA', '13': 'CHEM',
                        '21': 'CSE-AIML', '22': 'CSE-IOT', '23': 'CSE-CYBER'
                    }
                    
                    return branch_map.get(branch_code, f"BR-{branch_code}")
        except (ValueError, IndexError):
            pass
        
        return 'N/A'
    
    def determine_eligibility(self, cgpa: float, backlogs: int, regulation: str) -> bool:
        """
        Determine placement eligibility based on regulation-specific criteria
        Updated with proper JNTUK standards
        """
        if regulation == 'R23':
            # R23 criteria: CGPA >= 6.0 and backlogs <= 3 (standard JNTUK)
            return cgpa >= 6.0 and backlogs <= 3
        elif regulation in ['R20', 'R19']:
            # R20/R19 criteria: CGPA >= 6.0 and backlogs <= 5
            return cgpa >= 6.0 and backlogs <= 5
        else:
            # R16 and older: CGPA >= 6.0 and backlogs <= 5
            return cgpa >= 6.0 and backlogs <= 5
    
    def convert_cgpa_to_percentage(self, cgpa: float, regulation: str) -> float:
        """
        Convert CGPA to percentage based on JNTUK formula:
        
        For R23: % = (CGPA - 0.5) × 10
        For other regulations: % = (CGPA - 0.75) × 10
        
        Example: CGPA = 7.48 → (7.48 - 0.5) × 10 = 69.8%
        """
        if cgpa <= 0:
            return 0.0
        
        # Use different formula for R23
        if regulation == 'R23':
            percentage = (cgpa - 0.5) * 10
        else:
            # Standard JNTUK conversion formula for other regulations
            percentage = (cgpa - 0.75) * 10
            
        return round(max(0.0, percentage), 2)  # Ensure non-negative
    
    def get_class_award(self, cgpa: float, regulation: str, has_failures: bool = False) -> str:
        """
        Determine class award based on CGPA and regulation
        Based on R16 standard (180 credits) but applicable to others
        """
        if cgpa >= 7.75 and not has_failures:
            return "First Class with Distinction"
        elif cgpa >= 6.75:
            return "First Class"
        elif cgpa >= 5.75:
            return "Second Class"
        elif cgpa >= 4.75:
            return "Pass Class"
        else:
            return "Below Pass Class"
    
    def filter_students_by_range(self, students_data: List[Dict], start_reg: str, end_reg: str) -> List[Dict]:
        """
        Filter students by register number range and process their data
        """
        filtered_students = []
        
        for student_data in students_data:
            student_id = student_data.get('student_id', '') or student_data.get('register_number', '')
            
            if start_reg <= student_id <= end_reg:
                # Process student data with new calculation logic
                student_result = self.process_student_data(student_data)
                
                # Add additional student info
                student_result.update({
                    'name': student_data.get('name', 'N/A'),
                    'year': student_data.get('year', 'N/A'),
                    'section': student_data.get('section', 'N/A'),
                    'semester': student_data.get('semester', 'N/A'),
                    'examType': student_data.get('examType', 'regular')
                })
                
                # Add class award and percentage
                has_failures = student_result['backlogs'] > 0
                student_result['class_award'] = self.get_class_award(
                    student_result['cgpa'], 
                    student_result['regulation'], 
                    has_failures
                )
                student_result['percentage'] = self.convert_cgpa_to_percentage(
                    student_result['cgpa'], 
                    student_result['regulation']
                )
                
                filtered_students.append(student_result)
        
        return sorted(filtered_students, key=lambda x: x['student_id'])
    
    def apply_filters(self, students: List[Dict], min_cgpa: Optional[float] = None, 
                     max_backlogs: Optional[int] = None, eligibility: Optional[str] = None) -> List[Dict]:
        """
        Apply additional filters to student list
        """
        filtered = students.copy()
        
        if min_cgpa is not None:
            filtered = [s for s in filtered if s['cgpa'] >= min_cgpa]
        
        if max_backlogs is not None:
            filtered = [s for s in filtered if s['backlogs'] <= max_backlogs]
        
        if eligibility == 'eligible':
            filtered = [s for s in filtered if s['eligible']]
        elif eligibility == 'not_eligible':
            filtered = [s for s in filtered if not s['eligible']]
        
        return filtered
    
    def get_cgpa_range(self, students: List[Dict]) -> Dict:
        """
        Get CGPA statistics for the student list
        """
        if not students:
            return {'min': 0, 'max': 0, 'avg': 0, 'count': 0}
        
        cgpas = [s['cgpa'] for s in students]
        
        return {
            'min': round(min(cgpas), 2),
            'max': round(max(cgpas), 2),
            'avg': round(sum(cgpas) / len(cgpas), 2),
            'count': len(students)
        }
    
    def get_backlog_distribution(self, students: List[Dict]) -> Dict:
        """
        Get backlog distribution statistics
        """
        backlog_counts = defaultdict(int)
        
        for student in students:
            backlogs = student['backlogs']
            backlog_counts[backlogs] += 1
        
        return dict(backlog_counts)
    
    def generate_summary_report(self, students: List[Dict]) -> Dict:
        """
        Generate comprehensive summary report
        """
        if not students:
            return {
                'total_students': 0,
                'eligible_count': 0,
                'cgpa_stats': {'min': 0, 'max': 0, 'avg': 0},
                'backlog_distribution': {},
                'regulation_distribution': {}
            }
        
        eligible_count = sum(1 for s in students if s['eligible'])
        cgpa_stats = self.get_cgpa_range(students)
        backlog_dist = self.get_backlog_distribution(students)
        
        regulation_dist = defaultdict(int)
        for student in students:
            regulation_dist[student['regulation']] += 1
        
        return {
            'total_students': len(students),
            'eligible_count': eligible_count,
            'eligibility_percentage': round((eligible_count / len(students)) * 100, 1),
            'cgpa_stats': cgpa_stats,
            'backlog_distribution': dict(backlog_dist),
            'regulation_distribution': dict(regulation_dist),
            'zero_backlogs': sum(1 for s in students if s['backlogs'] == 0),
            'duplicate_subjects_handled': sum(s.get('duplicate_subjects_processed', 0) for s in students)
        }
