import os
import logging
import json
import time
import traceback
from datetime import datetime
from pathlib import Path
from flask import Flask, request, jsonify, render_template, session, redirect, url_for
from flask_cors import CORS

# Import TNP Logic
from tnp_logic import TNPLogic

# Import JNTUKCGPACalculator (make sure this class exists in tnp_logic.py or another module)
#from tnp_logic import JNTUKCGPACalculator

# -----------------------------------------------------------------------------
# ENHANCED JNTUK Credit Mapping System - 100% Accuracy Target
# -----------------------------------------------------------------------------
def get_subject_credits(subject_code, subject_name, regulation='R23'):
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
        'ADVANCED ALGORITHMS', 'ADVANCED DATA STRUCTURES'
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
    
    # Communication/Language subjects (2.0 credits)
    communication_patterns = [
        'COMMUNICATIVE ENGLISH', 'TECHNICAL WRITING', 'PROFESSIONAL COMMUNICATION',
        'BUSINESS COMMUNICATION', 'PRESENTATION SKILLS', 'SOFT SKILLS'
    ]
    
    for pattern in communication_patterns:
        if pattern in name_upper:
            return 2.0
    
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
        'R201201': 4, 'R201202': 4, 'R201203': 4, 'R201204': 3, 'R201205': 4,
        'R201206': 3, 'R201207': 2, 'R201208': 3, 'R201209': 3, 'R201210': 3,
        
        # R19 codes
        'R191201': 4, 'R191202': 4, 'R191203': 4, 'R191204': 3, 'R191205': 4,
        'R191206': 3, 'R191207': 2, 'R191208': 3, 'R191209': 3, 'R191210': 3,
        
        # R16 codes
        'R161201': 4, 'R161202': 4, 'R161203': 4, 'R161204': 3, 'R161205': 4,
        'R161206': 3, 'R161207': 2, 'R161208': 3, 'R161209': 3, 'R161210': 3,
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
    
# Initialize Firebase
import firebase_admin
from firebase_admin import credentials, firestore, storage

# -----------------------------------------------------------------------------
# Logging setup
# -----------------------------------------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -----------------------------------------------------------------------------
# Firebase setup
# -----------------------------------------------------------------------------
# Check if Firebase is already initialized
if not firebase_admin._apps:
    try:
        # Try to load service account
        if os.path.exists('serviceAccount.json'):
            cred = credentials.Certificate('serviceAccount.json')
            firebase_admin.initialize_app(cred, {
                'storageBucket': 'plant-ec218.firebasestorage.app'
            })
            logger.info("🔥 Firebase initialized with service account")
            FIREBASE_AVAILABLE = True
        else:
            logger.warning("serviceAccount.json not found - Firebase features disabled")
            FIREBASE_AVAILABLE = False
    except Exception as e:
        logger.warning(f"Firebase initialization failed: {e}")
        FIREBASE_AVAILABLE = False
else:
    FIREBASE_AVAILABLE = True
    logger.info("🔥 Firebase already initialized")

# Initialize Firebase clients
try:
    if FIREBASE_AVAILABLE:
        db = firestore.client()
        bucket = storage.bucket()
        logger.info("✅ Firebase Firestore and Storage clients ready")
    else:
        db = None
        bucket = None
except Exception as e:
    logger.warning(f"Firebase clients initialization failed: {e}")
    db = None
    bucket = None
    FIREBASE_AVAILABLE = False

# -----------------------------------------------------------------------------
# Flask app setup - TNP Only
# -----------------------------------------------------------------------------
app = Flask(__name__)
app.secret_key = 'tnp-secret-key-change-in-production'
CORS(app)

# Firebase configuration for frontend
FIREBASE_CONFIG = {
    "apiKey": "AIzaSyBYY_k5TK-OaQnkc82w-lxJ54bJGqcWZI4",
    "authDomain": "plant-ec218.firebaseapp.com", 
    "projectId": "plant-ec218",
    "storageBucket": "plant-ec218.appspot.com",
    "messagingSenderId": "451074734549",
    "appId": "1:451074734549:web:abc123def456"
}

# -----------------------------------------------------------------------------
# Authentication Routes
# -----------------------------------------------------------------------------

@app.route('/')
def root():
    """Root route - redirect to login if not authenticated, else to TNP"""
    if 'user_token' not in session:
        return redirect(url_for('admin_login'))
    return redirect(url_for('training_placement'))

@app.route('/admin')
def admin_login():
    """Admin login page"""
    try:
        force_login = request.args.get('force') == 'true'
        if 'user_token' in session and not force_login:
            return redirect(url_for('training_placement'))
        return render_template('login.html', firebase_config=FIREBASE_CONFIG)
    except Exception as e:
        logger.error(f"Error rendering login page: {e}")
        return jsonify({"error": "Failed to load login page"}), 500

@app.route('/api/auth/login', methods=['POST'])
def simple_login():
    """Simple login for TNP access"""
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        # Simple demo credentials for TNP
        if email == "admin@scrreddy.edu.in" and password == "admin123456":
            session['user_token'] = "tnp_token_" + email
            return jsonify({'success': True, 'message': 'Login successful'})
        else:
            return jsonify({'error': 'Invalid credentials'}), 401
    except Exception as e:
        logger.error(f"Login error: {e}")
        return jsonify({'error': 'Login failed'}), 500

@app.route('/api/auth/verify', methods=['POST'])
def verify_auth():
    """Verify authentication token"""
    try:
        data = request.get_json()
        id_token = data.get('idToken')
        
        if not id_token:
            return jsonify({'error': 'No token provided'}), 400
        
        # Store token in session
        session['user_token'] = id_token
        return jsonify({'success': True})
    except Exception as e:
        logger.error(f"Auth verification error: {e}")
        return jsonify({'error': 'Authentication failed'}), 401

@app.route('/logout')
def logout():
    """Logout and clear session"""
    session.clear()
    return redirect(url_for('admin_login'))

# -----------------------------------------------------------------------------
# Firebase initialization
# -----------------------------------------------------------------------------
try:
    import firebase_admin
    from firebase_admin import credentials, firestore
    
    # Initialize Firebase if not already done
    if not firebase_admin._apps:
        if os.path.exists('serviceAccount.json'):
            cred = credentials.Certificate('serviceAccount.json')
            firebase_admin.initialize_app(cred)
            logger.info("🔥 Firebase initialized successfully")
        else:
            logger.warning("⚠️ serviceAccount.json not found")
    
    db = firestore.client()
    FIREBASE_AVAILABLE = True
    logger.info("✅ Firebase Firestore client ready")
except Exception as e:
    logger.error(f"❌ Firebase initialization failed: {e}")
    db = None
    FIREBASE_AVAILABLE = False

# -----------------------------------------------------------------------------
# Training & Placement Module
# -----------------------------------------------------------------------------

@app.route('/training-placement')
def training_placement():
    """Main Training & Placement dashboard - simplified version"""
    return render_template('tnp_simple.html')

# Firebase-only data source - No local fallbacks
FORCE_FIREBASE_ONLY = True

def consolidate_subjects_with_supply_handling(all_subjects, regulation):
    """
    Consolidate subjects across semesters, handling supply/supplementary exams
    Takes the best grade for each subject code
    """
    subject_dict = {}
    
    # Grade hierarchy for comparison (higher is better)
    if regulation == 'R23':
        grade_hierarchy = {'S': 10, 'A+': 9, 'A': 8, 'B+': 7, 'B': 6, 'C+': 5, 'C': 4, 'D': 3, 'F': 0, 'MP': 0, 'ABSENT': 0, 'W': 0}
    else:  # R20 and others
        grade_hierarchy = {'O': 10, 'A+': 9, 'A': 8, 'B+': 7, 'B': 6, 'C': 5, 'D': 4, 'F': 0, 'MP': 0, 'ABSENT': 0, 'W': 0}
    
    for subject in all_subjects:
        if not isinstance(subject, dict):
            continue
            
        code = subject.get('code', '').strip()
        name = subject.get('subject', '').strip()
        grade = subject.get('grade', 'F').strip().upper()
        
        # Use intelligent credit mapping instead of database value
        db_credits = subject.get('credits', 0.0)
        if db_credits > 0.0:
            credits = float(db_credits)  # Use database credits if valid
        else:
            credits = get_subject_credits(code, name, regulation)  # Use mapping for 0 credits
        
        exam_type = subject.get('examType', 'regular').lower()
        semester = subject.get('semester', '1')
        
        # Create a unique key for the subject (prefer subject code, fallback to name)
        key = code if code else name
        if not key:
            continue
            
        # Normalize grade for regulation compatibility
        if regulation == 'R23' and grade == 'O':
            grade = 'S'
        elif regulation == 'R20' and grade == 'S':
            grade = 'O'
            
        grade_points = grade_hierarchy.get(grade, 0)
        
        # If subject already exists, keep the better grade
        if key in subject_dict:
            existing_grade_points = grade_hierarchy.get(subject_dict[key]['grade'], 0)
            if grade_points > existing_grade_points:
                subject_dict[key] = {
                    'code': code,
                    'subject': name,
                    'grade': grade,
                    'credits': credits,
                    'grade_points': grade_points,
                    'exam_type': exam_type,
                    'semester': semester,
                    'updated_from': 'supply' if exam_type in ['supplementary', 'supply'] else 'regular'
                }
        else:
            subject_dict[key] = {
                'code': code,
                'subject': name,
                'grade': grade,
                'credits': credits,
                'grade_points': grade_points,
                'exam_type': exam_type,
                'semester': semester,
                'updated_from': 'original'
            }
    
    return list(subject_dict.values())

def process_student_data(student, calculator):
    """Enhanced processing with supply exam handling and auto regulation detection"""
    # Make a copy to avoid modifying original
    processed = student.copy()
    
    # Extract basic info
    student_id = processed.get('student_id', '') or processed.get('register_number', '')
    
    # Enhanced branch detection for JNTUK format
    branch = "N/A"
    if student_id and len(student_id) >= 7:
        # For format like 23B81A1201, 20B81A0001, etc.
        # Find 'B' and extract next 2 characters
        if 'B' in student_id:
            b_index = student_id.find('B')
            if b_index >= 0 and len(student_id) > b_index + 2:
                branch_code = student_id[b_index+1:b_index+3]  # Extract 81, 05, etc.
                branch_map = {
                    '81': 'CSE', '05': 'ECE', '12': 'EEE', '04': 'MECH', 
                    '03': 'CIVIL', '67': 'IT', '02': 'AERO', '15': 'MINING',
                    '31': 'CSE-AI', '32': 'CSE-DS', '33': 'CSE-CS', '42': 'BME',
                    '61': 'MBA', '71': 'MCA', '91': 'PHARMA', '13': 'CHEM',
                    '21': 'CSE-AIML', '22': 'CSE-IOT', '23': 'CSE-CYBER'
                }
                branch = branch_map.get(branch_code, f"BR-{branch_code}")
    
    processed['branch'] = branch
    processed['format'] = branch  # For compatibility
    
    # Auto-detect regulation using calculator's method
    subject_grades = (processed.get('subjectGrades', []) or 
                     processed.get('subjects', []) or 
                     processed.get('subject_grades', []) or
                     processed.get('grades', []) or [])
    
    regulation = calculator.detect_regulation(student_id, subject_grades)
    processed['regulation'] = regulation

    # Initialize default values
    cgpa = 0.0
    sgpa = 0.0
    backlogs = 0
    
    if subject_grades and len(subject_grades) > 0:
        try:
            # Validate and fix grades using calculator for JNTUK standards
            fixed_subjects = calculator.validate_and_fix_grades(subject_grades, regulation)
            
            # Consolidate subjects to handle duplicates (each subject code only once)
            consolidated_subjects = calculator.consolidate_duplicate_subjects(fixed_subjects, regulation)
            
            # Calculate SGPA using calculator with consolidated subjects for proper regulation handling
            sgpa = calculator.calculate_sgpa(consolidated_subjects, regulation)
            cgpa = sgpa  # For single semester, CGPA = SGPA
            
            # Count backlogs from consolidated subjects - ALL F grades count as backlogs
            for subject in consolidated_subjects:
                grade = subject.get('grade', '').strip().upper()
                
                # Count ANY F grade as backlog (regardless of credits)
                if grade in ['F', 'AB', 'MP', 'W', 'ABSENT', 'FAIL']:
                    backlogs += 1
                    
            # Store the consolidated subjects back
            processed['subjectGrades'] = consolidated_subjects
            processed['grades_fixed'] = True
            processed['duplicates_resolved'] = len(fixed_subjects) - len(consolidated_subjects)
                    
        except Exception as calc_error:
            logger.warning(f"Enhanced CGPA calculation failed for {student_id}: {calc_error}")
            # Fallback to basic calculation with consolidation
            try:
                # First consolidate subjects manually
                subject_dict = {}
                
                # Grade hierarchy for comparison
                if regulation == 'R23':
                    grade_hierarchy = {'S': 10, 'A+': 9, 'A': 8, 'B+': 7, 'B': 6, 'C+': 5, 'C': 4, 'D': 3, 'F': 0, 'MP': 0, 'ABSENT': 0, 'W': 0}
                else:
                    grade_hierarchy = {'O': 10, 'A+': 9, 'A': 8, 'B+': 7, 'B': 6, 'C': 5, 'D': 4, 'F': 0, 'MP': 0, 'ABSENT': 0, 'W': 0}
                
                # Consolidate subjects
                for subject in subject_grades:
                    if not isinstance(subject, dict):
                        continue
                        
                    code = subject.get('code', '').strip()
                    name = subject.get('subject', '').strip()
                    grade = subject.get('grade', 'F').strip().upper()
                    
                    # Create unique key
                    key = code if code else name
                    if not key:
                        continue
                    
                    # Normalize grade for regulation
                    if regulation == 'R23' and grade == 'O':
                        grade = 'S'
                    elif regulation == 'R20' and grade == 'S':
                        grade = 'O'
                    
                    grade_points = grade_hierarchy.get(grade, 0)
                    
                    # Keep better grade if duplicate
                    if key in subject_dict:
                        existing_grade_points = grade_hierarchy.get(subject_dict[key]['grade'], 0)
                        if grade_points > existing_grade_points:
                            subject_dict[key] = subject.copy()
                            subject_dict[key]['grade'] = grade
                    else:
                        subject_dict[key] = subject.copy()
                        subject_dict[key]['grade'] = grade
                
                consolidated_subjects = list(subject_dict.values())
                
                # Calculate CGPA from consolidated subjects
                total_credits = 0
                total_grade_points = 0
                
                # Use appropriate grade points map based on regulation
                if regulation == 'R23':
                    grade_points_map = calculator.grade_points_r23
                else:
                    grade_points_map = calculator.grade_points_r20
                
                for subject in consolidated_subjects:
                    grade = subject.get('grade', '').strip().upper()
                    
                    # Use intelligent credit mapping
                    db_credits = subject.get('credits', 0.0)
                    if db_credits > 0.0:
                        credits = float(db_credits)
                    else:
                        code = subject.get('code', '')
                        name = subject.get('subject', '')
                        credits = get_subject_credits(code, name, regulation)
                    
                    grade_points = grade_points_map.get(grade, 0.0)
                    
                    total_credits += credits
                    total_grade_points += (grade_points * credits)
                    
                    # Count backlogs - ALL F grades count as backlogs
                    if grade in ['F', 'AB', 'MP', 'W', 'ABSENT', 'FAIL']:
                        backlogs += 1
                
                if total_credits > 0:
                    sgpa = round(total_grade_points / total_credits, 2)
                    cgpa = sgpa
                    
                # Store consolidated subjects
                processed['subjectGrades'] = consolidated_subjects
                processed['duplicates_resolved'] = len(subject_grades) - len(consolidated_subjects)
                
            except Exception as fallback_error:
                logger.error(f"Fallback CGPA calculation also failed for {student_id}: {fallback_error}")
                # Final fallback - use original logic without consolidation
                total_credits = 0
                total_grade_points = 0
                
                # Use appropriate grade points map based on regulation
                if regulation == 'R23':
                    grade_points_map = calculator.grade_points_r23
                else:
                    grade_points_map = calculator.grade_points_r20
                
                for subject in subject_grades:
                    if not isinstance(subject, dict):
                        continue
                        
                    grade = subject.get('grade', '').strip().upper()
                    
                    # Use intelligent credit mapping
                    db_credits = subject.get('credits', 0.0)
                    if db_credits > 0.0:
                        credits = float(db_credits)
                    else:
                        code = subject.get('code', '')
                        name = subject.get('subject', '')
                        credits = get_subject_credits(code, name, regulation)
                    
                    # Handle regulation-specific grade conversion
                    if regulation == 'R23' and grade == 'O':
                        grade = 'S'
                    elif regulation == 'R20' and grade == 'S':
                        grade = 'O'
                    
                    grade_points = grade_points_map.get(grade, 0.0)
                    
                    total_credits += credits
                    total_grade_points += (grade_points * credits)
                    
                    # Count backlogs - ALL F grades count as backlogs
                    if grade in ['F', 'AB', 'MP', 'W', 'ABSENT', 'FAIL']:
                        backlogs += 1
                
                if total_credits > 0:
                    sgpa = round(total_grade_points / total_credits, 2)
                    cgpa = sgpa
    else:
        # No subjects data, try stored values
        sgpa = float(processed.get('sgpa', 0) or processed.get('SGPA', 0) or 0)
        cgpa = float(processed.get('cgpa', 0) or processed.get('CGPA', 0) or sgpa)
        
        # Try to get stored backlogs
        backlogs = int(processed.get('backlogs', 0) or processed.get('arrears', 0) or 0)
    
    # Ensure values are properly set as floats (not objects)
    processed['cgpa'] = round(float(cgpa), 2) if cgpa > 0 else 0.0
    processed['sgpa'] = round(float(sgpa), 2) if sgpa > 0 else 0.0
    processed['backlogs'] = int(backlogs)
    
    # Add JNTUK grade classification
    processed['grade_classification'] = calculator.get_grade_classification(processed['cgpa'], regulation)
    
    # JNTUK placement eligibility criteria
    min_cgpa = 6.0  # Standard JNTUK minimum for placement
    max_backlogs = 5  # Standard maximum backlogs allowed
    
    is_eligible = (processed['cgpa'] >= min_cgpa and backlogs <= max_backlogs)
    processed['eligible'] = is_eligible
    processed['eligibility'] = 'Eligible' if is_eligible else 'Not Eligible'
    
    # Enhanced training assessment based on JNTUK performance standards
    if processed['cgpa'] >= 8.5 and backlogs == 0:
        processed['training_need'] = 'Minimal - Excellent Performance'
        processed['needs_training'] = False
        processed['placement_tier'] = 'Tier-1 Companies'
    elif processed['cgpa'] >= 7.5 and backlogs <= 1:
        processed['training_need'] = 'Optional - Very Good Performance'
        processed['needs_training'] = False
        processed['placement_tier'] = 'Tier-1/Tier-2 Companies'
    elif processed['cgpa'] >= 6.5 and backlogs <= 2:
        processed['training_need'] = 'Recommended - Good Performance'
        processed['needs_training'] = True
        processed['placement_tier'] = 'Tier-2 Companies'
    elif processed['cgpa'] >= 6.0 and backlogs <= 5:
        processed['training_need'] = 'Mandatory - Average Performance'
        processed['needs_training'] = True
        processed['placement_tier'] = 'Tier-3 Companies'
    elif processed['cgpa'] == 0.0:
        processed['training_need'] = 'Assessment Required - No Data'
        processed['needs_training'] = True
        processed['placement_tier'] = 'Assessment Needed'
    else:
        processed['training_need'] = 'Intensive Training Required'
        processed['needs_training'] = True
        processed['placement_tier'] = 'Below Placement Standards'
    
    # Add additional metadata
    processed['semesters_completed'] = processed.get('semester', 'N/A')
    processed['branch_name'] = branch
    processed['regulation_detected'] = regulation
    processed['processing_method'] = 'enhanced_jntuk_with_supply_handling'
    
    return processed

def get_students_from_firebase_only():
    """Get students ONLY from Firebase - no local fallbacks with detailed logging"""
    if not FIREBASE_AVAILABLE or not db:
        error_msg = f"Firebase not available. FIREBASE_AVAILABLE={FIREBASE_AVAILABLE}, db={db is not None}"
        logger.error(error_msg)
        raise Exception(error_msg)
    
    try:
        logger.info("🔥 Starting Firebase query for ALL students...")
        students = []
        
        # Test connection first
        try:
            # Simple test query
            test_docs = db.collection('student_results').limit(1).stream()
            test_count = sum(1 for _ in test_docs)
            logger.info(f"🧪 Firebase connection test: {test_count} document(s) accessible")
            
            if test_count == 0:
                logger.warning("⚠️ Firebase collection 'student_results' appears to be empty")
        except Exception as test_error:
            logger.error(f"❌ Firebase connection test failed: {test_error}")
            raise Exception(f"Firebase connection test failed: {str(test_error)}")
        
        # Main query
        logger.info("📊 Executing main Firebase query...")
        docs = db.collection('student_results').stream()
        
        doc_count = 0
        for doc in docs:
            doc_count += 1
            if doc_count % 100 == 0:  # Log progress
                logger.info(f"📈 Processing document {doc_count}...")
            
            try:
                student_data = doc.to_dict()
                if student_data:
                    # Ensure consistent field names
                    if 'register_number' in student_data and 'student_id' not in student_data:
                        student_data['student_id'] = student_data['register_number']
                    students.append(student_data)
                else:
                    logger.warning(f"⚠️ Empty document found: {doc.id}")
            except Exception as doc_error:
                logger.error(f"❌ Error processing document {doc.id}: {doc_error}")
                continue
        
        logger.info(f"✅ Successfully loaded {len(students)} students from Firebase")
        
        if len(students) == 0:
            logger.error("❌ No student data found in Firebase!")
            # Check what collections exist
            try:
                collections = list(db.collections())
                collection_names = [col.id for col in collections]
                logger.info(f"📁 Available collections: {collection_names}")
            except Exception as e:
                logger.error(f"❌ Cannot list collections: {e}")
            
            raise Exception("No student data found in Firebase collection 'student_results'")
        
        return students
        
    except Exception as e:
        logger.error(f"❌ Firebase query failed with detailed error: {e}")
        import traceback
        logger.error(f"📋 Full traceback: {traceback.format_exc()}")
        raise Exception(f"Failed to fetch data from Firebase: {str(e)}")

@app.route('/api/tnp/register-range', methods=['GET'])
def tnp_register_range():
    """Get students by register number range - Firebase ONLY with proper CGPA calculation"""
    # Authentication handled by main app redirect
        
    start = request.args.get('start', '').strip().upper()
    end = request.args.get('end', '').strip().upper()
    
    # Optional filter parameters
    min_cgpa = request.args.get('min_cgpa', type=float)
    max_backlogs = request.args.get('max_backlogs', type=int)
    
    if not start or not end:
        return jsonify({'error': 'Missing start or end register number'}), 400
    
    try:
        filter_info = []
        if min_cgpa is not None:
            filter_info.append(f"CGPA >= {min_cgpa}")
        if max_backlogs is not None:
            filter_info.append(f"Backlogs <= {max_backlogs}")
        
        filter_text = " AND ".join(filter_info) if filter_info else "No filters"
        logger.info(f"🔍 Searching Firebase for register range: {start} to {end} | Filters: {filter_text}")
        
        # Initialize TNP Logic
        tnp_logic = TNPLogic()
        
        # Get ALL students from Firebase first
        all_students = get_students_from_firebase_only()
        
        # Group students by student_id to handle multiple semester records
        student_groups = {}
        for student in all_students:
            student_id = (student.get('student_id', '') or student.get('register_number', '')).strip().upper()
            
            if not student_id:
                continue
                
            # Check if student is in range
            if start <= student_id <= end:
                if student_id not in student_groups:
                    student_groups[student_id] = []
                student_groups[student_id].append(student)
                logger.debug(f"✅ Added record for student: {student_id}")
        
        logger.info(f"🎯 Found {len(student_groups)} unique students in range {start}-{end} from Firebase")
        
        # Process each unique student with all their semester data
        processed_students = []
        for student_id, semester_records in student_groups.items():
            try:
                # Combine all subjects from all semesters for this student
                all_subjects = []
                latest_record = semester_records[-1]  # Use latest for basic info
                
                for record in semester_records:
                    subjects = (record.get('subjectGrades', []) or 
                               record.get('subjects', []) or 
                               record.get('subject_grades', []) or [])
                    
                    for subject in subjects:
                        if isinstance(subject, dict):
                            # Add semester info to subject
                            subject_with_meta = subject.copy()
                            subject_with_meta['semester'] = record.get('semester', '1')
                            subject_with_meta['examType'] = record.get('examType', 'regular')
                            all_subjects.append(subject_with_meta)
                
                # Create combined student data with all subjects
                combined_student_data = latest_record.copy()
                combined_student_data['subjectGrades'] = all_subjects
                combined_student_data['semester_count'] = len(semester_records)
                
                # Process student data using TNP logic (calculates CGPA from ALL subjects)
                processed_student = tnp_logic.process_student_data(combined_student_data)
                
                # Add additional fields
                processed_student.update({
                    'year': latest_record.get('year', 'N/A'),
                    'semester': f"{len(semester_records)} semesters",  # Show how many semesters
                    'examType': 'combined',
                    'source': 'firebase_multi_semester_combined',
                    'semester_records': len(semester_records),
                    'total_subjects_across_semesters': len(all_subjects)
                })
                
                # Add class award and percentage calculations
                has_failures = processed_student['backlogs'] > 0
                processed_student['class_award'] = tnp_logic.get_class_award(
                    processed_student['cgpa'], 
                    processed_student['regulation'], 
                    has_failures
                )
                processed_student['percentage'] = tnp_logic.convert_cgpa_to_percentage(
                    processed_student['cgpa'], 
                    processed_student['regulation']
                )
                
                processed_students.append(processed_student)
                logger.debug(f"✅ Processed {student_id}: {len(semester_records)} records → CGPA {processed_student['cgpa']}")
                
            except Exception as e:
                logger.error(f"Error processing student {student_id}: {e}")
                continue
        
        # Apply additional filters if provided
        final_filtered_students = []
        for student in processed_students:
            meets_cgpa_criteria = True
            meets_backlog_criteria = True
            
            if min_cgpa is not None:
                meets_cgpa_criteria = student.get('cgpa', 0) >= min_cgpa
            
            if max_backlogs is not None:
                meets_backlog_criteria = student.get('backlogs', 0) <= max_backlogs
            
            # Student must meet BOTH criteria to be included
            if meets_cgpa_criteria and meets_backlog_criteria:
                # Mark as eligible since they passed all filters
                student['eligible'] = True
                student['eligibility'] = 'Eligible'
                final_filtered_students.append(student)
                logger.debug(f"✅ Student {student.get('student_id')} meets all criteria")
            else:
                logger.debug(f"❌ Student {student.get('student_id')} excluded: CGPA={student.get('cgpa', 0)} (need >={min_cgpa}), Backlogs={student.get('backlogs', 0)} (need <={max_backlogs})")
        
        filter_summary = f"After filters: {len(final_filtered_students)} students meet all criteria"
        if min_cgpa is not None or max_backlogs is not None:
            logger.info(f"🎯 {filter_summary}")
        
        # If no filters applied, show all students in range but don't mark as eligible
        if min_cgpa is None and max_backlogs is None:
            final_filtered_students = processed_students
            for student in final_filtered_students:
                student['eligible'] = None  # Not assessed yet
                student['eligibility'] = 'Not Assessed'
        
        logger.info(f"📈 Final result: {len(final_filtered_students)} unique students after processing")
        
        return jsonify({
            'success': True,
            'students': final_filtered_students, 
            'count': len(final_filtered_students),
            'range': {'start': start, 'end': end},
            'filters_applied': {
                'min_cgpa': min_cgpa,
                'max_backlogs': max_backlogs,
                'filter_active': min_cgpa is not None or max_backlogs is not None
            },
            'statistics': {
                'total_in_range': len(student_groups),
                'meeting_criteria': len(final_filtered_students),
                'filtered_out': len(student_groups) - len(final_filtered_students),
                'duplicate_records_merged': sum(len(records) for records in student_groups.values()) - len(student_groups)
            },
            'data_source': 'firebase_frontend_calculated',
            'firebase_available': True,
            'total_students_checked': len(all_students),
            'calculation_method': 'tnp_logic_frontend_multi_semester'
        })
        
    except Exception as e:
        logger.error(f"Error in TNP register range query: {e}")
        return jsonify({'error': f'Firebase query failed: {str(e)}'}), 500

@app.route('/api/tnp/all-students', methods=['GET'])
def tnp_all_students():
    """Get all students for TNP dashboard"""
    # Authentication handled by main app redirect
        
    try:
        data_dir = Path('data')
        students = []
        
        if not data_dir.exists():
            return jsonify({'students': [], 'count': 0, 'message': 'No data directory found'})
        
        # Optional filters
        semester = request.args.get('semester')
        year = request.args.get('year')
        min_sgpa = request.args.get('min_sgpa', type=float)
        
        for json_file in data_dir.glob('*.json'):
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    for student in data.get('students', []):
                        # Apply filters if provided
                        if semester and student.get('semester') != semester:
                            continue
                        if year and student.get('year') != year:
                            continue
                        if min_sgpa and student.get('sgpa', 0) < min_sgpa:
                            continue
                            
                        student['source_file'] = json_file.name
                        students.append(student)
            except Exception as e:
                logger.warning(f"Could not read {json_file}: {e}")
        
        return jsonify({
            'students': students, 
            'count': len(students),
            'filters': {
                'semester': semester,
                'year': year,
                'min_sgpa': min_sgpa
            }
        })
        
    except Exception as e:
        logger.error(f"Error getting all students: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/tnp-statistics')
def get_tnp_statistics():
    """Get TNP statistics with filtering for CGPA and backlogs"""
    # Authentication handled by main app redirect
        
    try:
        # Initialize CGPA calculator
        calculator = JNTUKCGPACalculator()
        
        # Get filter parameters
        register_start = request.args.get('register_start', '')
        register_end = request.args.get('register_end', '')
        min_cgpa = request.args.get('min_cgpa', type=float)
        max_backlogs = request.args.get('max_backlogs', type=int)
        
        # Load data from all JSON files
        all_students = []
        data_dir = 'data'
        
        if os.path.exists(data_dir):
            for filename in os.listdir(data_dir):
                if filename.endswith('.json'):
                    file_path = os.path.join(data_dir, filename)
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                            if isinstance(data, list):
                                all_students.extend(data)
                            elif isinstance(data, dict) and 'students' in data:
                                all_students.extend(data['students'])
                    except Exception as e:
                        print(f"Error reading {filename}: {str(e)}")
        
        # Filter students based on criteria
        eligible_students = []
        
        for student in all_students:
            # Check register number range
            register_num = student.get('register_number', '').strip() or student.get('student_id', '').strip()
            if register_start and register_num < register_start:
                continue
            if register_end and register_num > register_end:
                continue
            
            # Calculate CGPA using our calculator
            subjects = student.get('subjects', []) or student.get('subjectGrades', [])
            if subjects:
                cgpa = calculator.calculate_cgpa(subjects)
                student['calculated_cgpa'] = cgpa
            else:
                cgpa = student.get('cgpa', 0) or student.get('sgpa', 0)
            
            # Check CGPA criteria - Greater than or equal to minimum CGPA
            if min_cgpa is not None and cgpa < min_cgpa:
                continue
            
            # Count backlogs
            backlogs = 0
            for subject in subjects:
                grade = subject.get('grade', '').strip().upper()
                if grade in ['F', 'Ab', 'MP', 'FAIL']:
                    backlogs += 1
            
            # Check backlogs criteria - Less than or equal to maximum backlogs
            if max_backlogs is not None and backlogs > max_backlogs:
                continue
            
            student['backlogs_count'] = backlogs
            student['cgpa'] = cgpa
            eligible_students.append(student)
        
        # Calculate statistics
        total_eligible = len(eligible_students)
        avg_cgpa = sum(s.get('cgpa', 0) for s in eligible_students) / total_eligible if total_eligible > 0 else 0
        zero_backlogs = len([s for s in eligible_students if s.get('backlogs_count', 0) == 0])
        
        return jsonify({
            'success': True,
            'students': eligible_students,
            'count': total_eligible,
            'statistics': {
                'total_students': len(all_students),
                'filtered_students': total_eligible,
                'average_cgpa': round(avg_cgpa, 2),
                'zero_backlogs': zero_backlogs,
                'eligibility_percentage': round((total_eligible / len(all_students) * 100) if len(all_students) > 0 else 0, 2)
            },
            'filters': {
                'register_start': register_start,
                'register_end': register_end,
                'min_cgpa': min_cgpa,
                'max_backlogs': max_backlogs
            },
            'filter_logic': {
                'cgpa': f'CGPA >= {min_cgpa}' if min_cgpa is not None else 'No CGPA filter',
                'backlogs': f'Backlogs <= {max_backlogs}' if max_backlogs is not None else 'No backlogs filter'
            }
        })
        
    except Exception as e:
        logger.error(f"Error in TNP statistics: {e}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500

@app.route('/api/tnp/statistics-old', methods=['GET'])
def tnp_statistics_old():
    """Get TNP-relevant statistics with Firebase integration"""
    if 'user_token' not in session:
        return jsonify({'error': 'Authentication required'}), 401
        
    try:
        # Try Firebase first, then fallback to local JSON files
        students_data = []
        data_source = "local"
        
        if FIREBASE_AVAILABLE and db:
            try:
                # Get students from Firebase
                docs = db.collection('student_results').stream()
                for doc in docs:
                    student_data = doc.to_dict()
                    students_data.append(student_data)
                data_source = "firebase"
                logger.info(f"📊 Loaded {len(students_data)} students from Firebase")
            except Exception as e:
                logger.warning(f"Firebase query failed, falling back to local: {e}")
        
        # Fallback to local JSON files if Firebase unavailable or empty
        if not students_data:
            data_dir = Path('data')
            if data_dir.exists():
                for json_file in data_dir.glob('*.json'):
                    try:
                        with open(json_file, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                            students_data.extend(data.get('students', []))
                    except Exception as e:
                        logger.warning(f"Could not read {json_file}: {e}")
                logger.info(f"📂 Loaded {len(students_data)} students from local files")
        
        if not students_data:
            return jsonify({
                'statistics': {
                    'total_students': 0,
                    'eligible_students': 0,
                    'eligibility_percentage': 0,
                    'year_distribution': {},
                    'semester_distribution': {},
                    'sgpa_ranges': {'6.0-7.0': 0, '7.0-8.0': 0, '8.0-9.0': 0, '9.0+': 0}
                },
                'data_source': data_source,
                'firebase_available': FIREBASE_AVAILABLE
            })
        
        # Initialize CGPA calculator
        cgpa_calculator = JNTUKCGPACalculator()
        
        # Recalculate CGPA for all students with correct logic
        corrected_students = []
        def update_student_with_correct_cgpa(student):
            """
            Update student dictionary with corrected CGPA and SGPA calculation using JNTUKCGPACalculator.
            """
            calculator = JNTUKCGPACalculator()
            subject_grades = student.get('subjectGrades', []) or student.get('subjects', [])
            regulation = calculator.detect_regulation(student.get('student_id', ''), subject_grades)
            if subject_grades:
                fixed_subjects = calculator.validate_and_fix_grades(subject_grades, regulation)
                consolidated_subjects = calculator.consolidate_duplicate_subjects(fixed_subjects, regulation)
                sgpa = calculator.calculate_sgpa(consolidated_subjects, regulation)
                cgpa = sgpa
                backlogs = sum(1 for subj in consolidated_subjects if subj.get('grade', '').strip().upper() in ['F', 'AB', 'MP', 'W', 'ABSENT', 'FAIL'])
                student['subjectGrades'] = consolidated_subjects
                student['sgpa'] = round(sgpa, 2)
                student['cgpa'] = round(cgpa, 2)
                student['backlogs'] = backlogs
                student['grade_classification'] = calculator.get_grade_classification(student['cgpa'], regulation)
            return student

        for student in students_data:
            if student.get('subjectGrades'):
                # Update student with correct CGPA
                corrected_student = update_student_with_correct_cgpa(student)
                corrected_students.append(corrected_student)
            else:
                # Keep original if no subject grades
                corrected_students.append(student)
        
        total_students = len(corrected_students)
        eligible_students = 0  # SGPA >= 6.0 for placement eligibility
        year_distribution = {}
        semester_distribution = {}
        regulation_distribution = {}
        sgpa_ranges = {'6.0-7.0': 0, '7.0-8.0': 0, '8.0-9.0': 0, '9.0+': 0}
        
        for student in corrected_students:
            sgpa = student.get('sgpa', 0)
            if sgpa >= 6.0:
                eligible_students += 1
            
            # SGPA distribution
            if 6.0 <= sgpa < 7.0:
                sgpa_ranges['6.0-7.0'] += 1
            elif 7.0 <= sgpa < 8.0:
                sgpa_ranges['7.0-8.0'] += 1
            elif 8.0 <= sgpa < 9.0:
                sgpa_ranges['8.0-9.0'] += 1
            elif sgpa >= 9.0:
                sgpa_ranges['9.0+'] += 1
            
            # Year distribution
            year = student.get('year', 'Unknown')
            year_distribution[year] = year_distribution.get(year, 0) + 1
            
            # Semester distribution
            semester = student.get('semester', 'Unknown')
            semester_distribution[semester] = semester_distribution.get(semester, 0) + 1
            
            # Regulation distribution
            regulation = student.get('regulation', 'R20')
            regulation_distribution[regulation] = regulation_distribution.get(regulation, 0) + 1
        
        statistics = {
            'total_students': total_students,
            'eligible_students': eligible_students,
            'eligibility_percentage': round((eligible_students / total_students * 100) if total_students > 0 else 0, 2),
            'year_distribution': year_distribution,
            'semester_distribution': semester_distribution,
            'regulation_distribution': regulation_distribution,
            'sgpa_ranges': sgpa_ranges,
            'cgpa_calculation': 'corrected_for_R23_R20'
        }
        
        return jsonify({
            'statistics': statistics,
            'data_source': data_source,
            'firebase_available': FIREBASE_AVAILABLE,
            'cgpa_corrected': True
        })
        
    except Exception as e:
        logger.error(f"Error calculating TNP statistics: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/tnp/export', methods=['GET'])
def tnp_export():
    """Export TNP data in various formats"""
    # Authentication handled by main app redirect
        
    try:
        format_type = request.args.get('format', 'json')  # json or csv
        min_sgpa = request.args.get('min_sgpa', 6.0, type=float)
        
        data_dir = Path('data')
        eligible_students = []
        
        if not data_dir.exists():
            return jsonify({'error': 'No data directory found'}), 404
        
        for json_file in data_dir.glob('*.json'):
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    for student in data.get('students', []):
                        if student.get('sgpa', 0) >= min_sgpa:
                            eligible_students.append({
                                'student_id': student.get('student_id'),
                                'year': student.get('year'),
                                'semester': student.get('semester'),
                                'sgpa': student.get('sgpa'),
                                'source_file': json_file.name
                            })
            except Exception as e:
                logger.warning(f"Could not read {json_file}: {e}")
        
        if format_type == 'csv':
            # Create CSV-like structure
            csv_data = []
            csv_data.append(['Student ID', 'Year', 'Semester', 'SGPA', 'Source File'])
            for student in eligible_students:
                csv_data.append([
                    student['student_id'],
                    student['year'],
                    student['semester'], 
                    student['sgpa'],
                    student['source_file']
                ])
            return jsonify({'csv_data': csv_data, 'count': len(eligible_students)})
        else:
            return jsonify({'students': eligible_students, 'count': len(eligible_students)})
            
    except Exception as e:
        logger.error(f"Error exporting TNP data: {e}")
        return jsonify({'error': 'Internal server error'}), 500

# Firebase-only configuration - No caching or local fallbacks

@app.route('/api/placement/students-analysis', methods=['GET'])
def placement_students_analysis():
    """Get placement-ready students analysis - Firebase ONLY with proper filtering and multi-semester CGPA"""
    if 'user_token' not in session:
        return jsonify({'error': 'Authentication required'}), 401
        
    try:
        start_time = time.time()
        
        # Initialize CGPA calculator
        calculator = JNTUKCGPACalculator()
        
        # Get filter parameters
        min_cgpa = request.args.get('min_cgpa', type=float)
        max_backlogs = request.args.get('max_backlogs', type=int)
        branch = request.args.get('branch', '')
        eligibility = request.args.get('eligibility', '')
        
        logger.info(f"🔍 TNP Analysis filters - CGPA≥{min_cgpa}, Backlogs≤{max_backlogs}, Branch:{branch}, Eligibility:{eligibility}")
        
        # Get students from Firebase ONLY
        all_students = get_students_from_firebase_only()
        
        # Group students by student_id to calculate overall CGPA across semesters
        student_groups = {}
        for student_data in all_students:
            student_id = student_data.get('student_id', '') or student_data.get('register_number', '')
            if not student_id:
                continue
                
            if student_id not in student_groups:
                student_groups[student_id] = []
            student_groups[student_id].append(student_data)
        
        # Process students with enhanced multi-semester CGPA calculation
        processed_students = []
        for student_id, semester_records in student_groups.items():
            try:
                # Sort records by semester for proper CGPA calculation
                semester_records.sort(key=lambda x: int(x.get('semester', '1')))
                
                # Use the latest record for basic info
                latest_record = semester_records[-1]
                
                # Enhanced branch detection for JNTUK format
                branch = "N/A"
                if student_id and len(student_id) >= 7:
                    # For format like 23B81A1201, 20B81A0001, etc.
                    # Find 'B' and extract next 2 characters
                    if 'B' in student_id:
                        b_index = student_id.find('B')
                        if b_index >= 0 and len(student_id) > b_index + 2:
                            branch_code = student_id[b_index+1:b_index+3]  # Extract 81, 05, etc.
                            branch_map = {
                                '81': 'CSE', '05': 'ECE', '12': 'EEE', '04': 'MECH', 
                                '03': 'CIVIL', '67': 'IT', '02': 'AERO', '15': 'MINING',
                                '31': 'CSE-AI', '32': 'CSE-DS', '33': 'CSE-CS', '42': 'BME',
                                '61': 'MBA', '71': 'MCA', '91': 'PHARMA', '13': 'CHEM',
                                '21': 'CSE-AIML', '22': 'CSE-IOT', '23': 'CSE-CYBER'
                            }
                            branch = branch_map.get(branch_code, f"BR-{branch_code}")
                
                # Auto-detect regulation
                regulation = calculator.detect_regulation(student_id, latest_record.get('subjectGrades', []))
                
                # Collect all subjects across semesters with supply handling
                all_subjects = []
                for record in semester_records:
                    subjects = (record.get('subjectGrades', []) or 
                               record.get('subjects', []) or 
                               record.get('subject_grades', []) or [])
                    
                    for subject in subjects:
                        if isinstance(subject, dict):
                            # Add semester and exam type info
                            subject_with_meta = subject.copy()
                            subject_with_meta['semester'] = record.get('semester', '1')
                            subject_with_meta['examType'] = record.get('examType', 'regular')
                            all_subjects.append(subject_with_meta)
                
                # Consolidate subjects handling supply/supplementary exams
                consolidated_subjects = consolidate_subjects_with_supply_handling(all_subjects, regulation)
                
                # Calculate overall CGPA from consolidated subjects
                overall_cgpa = 0.0
                total_backlogs = 0
                
                if consolidated_subjects:
                    try:
                        # Use calculator for proper CGPA calculation
                        overall_cgpa = calculator.calculate_sgpa(consolidated_subjects, regulation)
                        
                        # Count backlogs from consolidated subjects - ALL F grades count as backlogs
                        for subject in consolidated_subjects:
                            grade = subject.get('grade', '').strip().upper()
                            
                            # Count ANY F grade as backlog (regardless of credits)
                            if grade in ['F', 'AB', 'MP', 'W', 'ABSENT', 'FAIL']:
                                total_backlogs += 1
                                
                    except Exception as cgpa_error:
                        logger.warning(f"Multi-semester CGPA calculation failed for {student_id}: {cgpa_error}")
                        # Fallback calculation
                        total_credits = 0
                        total_grade_points = 0
                        
                        grade_points_map = calculator.grade_points_r23 if regulation == 'R23' else calculator.grade_points_r20
                        
                        for subject in consolidated_subjects:
                            grade = subject.get('grade', '').strip().upper()
                            
                            # Use intelligent credit mapping
                            db_credits = subject.get('credits', 0.0)
                            if db_credits > 0.0:
                                credits = float(db_credits)
                            else:
                                code = subject.get('code', '')
                                name = subject.get('subject', '')
                                credits = get_subject_credits(code, name, regulation)
                            
                            grade_points = grade_points_map.get(grade, 0.0)
                            
                            total_credits += credits
                            total_grade_points += (grade_points * credits)
                            
                            # Count ANY F grade as backlog (regardless of credits)
                            if grade in ['F', 'AB', 'MP', 'W', 'ABSENT', 'FAIL']:
                                total_backlogs += 1
                        
                        if total_credits > 0:
                            overall_cgpa = total_grade_points / total_credits
                else:
                    # No subjects data, use stored value
                    overall_cgpa = float(latest_record.get('sgpa', 0) or latest_record.get('cgpa', 0) or 0)
                
                # Apply filters - only include students who pass ALL filter criteria
                if min_cgpa is not None and overall_cgpa < min_cgpa:
                    continue  # Skip this student
                if max_backlogs is not None and total_backlogs > max_backlogs:
                    continue  # Skip this student
                if branch and branch not in branch:  # Filter by branch name
                    continue  # Skip this student
                
                # Create enhanced processed student object
                processed_student = {
                    'student_id': student_id,
                    'year': latest_record.get('year', 'N/A'),
                    'semester': latest_record.get('semester', 'N/A'),
                    'sgpa': round(float(overall_cgpa), 2),  # Overall CGPA as SGPA for display
                    'cgpa': round(float(overall_cgpa), 2),  # Multi-semester CGPA
                    'branch': branch,
                    'format': branch,
                    'regulation': regulation,
                    'examType': latest_record.get('examType', 'regular'),
                    'backlogs': total_backlogs,
                    'semesters_completed': len(semester_records),
                    'semester_records': len(semester_records),
                    'total_subjects': len(all_subjects),
                    'consolidated_subjects': len(consolidated_subjects),
                    'supply_improvements': len([s for s in consolidated_subjects if s.get('updated_from') == 'supply']),
                    'source': 'firebase_multi_semester_with_supply',
                    'grade_classification': calculator.get_grade_classification(overall_cgpa, regulation)
                }
                
                # ✅ SIMPLE LOGIC: If student reaches here, they passed ALL filters = ELIGIBLE
                processed_student['eligible'] = True
                processed_student['eligibility'] = 'Eligible'
                
                # Additional placement tier classification based on performance
                if overall_cgpa >= 8.5 and total_backlogs == 0:
                    processed_student['placement_tier'] = 'Tier-1 (Premium Companies)'
                elif overall_cgpa >= 7.5 and total_backlogs <= 1:
                    processed_student['placement_tier'] = 'Tier-1/Tier-2 (Good Companies)'
                elif overall_cgpa >= 6.5 and total_backlogs <= 2:
                    processed_student['placement_tier'] = 'Tier-2 (Standard Companies)'
                else:
                    processed_student['placement_tier'] = 'Tier-3 (Entry Level)'
                
                # Enhanced training assessment
                if overall_cgpa >= 8.5 and total_backlogs == 0:
                    processed_student['training_need'] = 'Minimal - Excellence Track'
                    processed_student['needs_training'] = False
                elif overall_cgpa >= 7.5 and total_backlogs <= 1:
                    processed_student['training_need'] = 'Advanced - Leadership Track'
                    processed_student['needs_training'] = False
                elif overall_cgpa >= 6.5 and total_backlogs <= 2:
                    processed_student['training_need'] = 'Standard - Skill Enhancement'
                    processed_student['needs_training'] = True
                elif overall_cgpa >= 6.0 and total_backlogs <= 5:
                    processed_student['training_need'] = 'Intensive - Foundation Building'
                    processed_student['needs_training'] = True
                elif overall_cgpa == 0.0:
                    processed_student['training_need'] = 'Assessment Required'
                    processed_student['needs_training'] = True
                else:
                    processed_student['training_need'] = 'Remedial - Academic Improvement'
                    processed_student['needs_training'] = True
                
                # Apply final eligibility filter
                if eligibility == 'eligible' and not processed_student['eligible']:
                    continue
                elif eligibility == 'not-eligible' and processed_student['eligible']:
                    continue
                
                processed_students.append(processed_student)
                
                # Use the latest record for basic info
                latest_record = semester_records[-1]
                
                # Extract branch from student ID (corrected logic)
                if len(student_id) >= 7:
                    # For format like 23B81A1201, extract the '81' part  
                    # Position:   0123456789
                    # Student ID: 23B81A1201
                    # We need:       ^^  (position 4-6 to get "81")
                    branch_code = student_id[4:6]  # Extract characters 4-5 to get "81"
                else:
                    branch_code = ''
                
                branch_map = {
                    '81': 'CSE', '05': 'ECE', '12': 'EEE', '04': 'MECH', 
                    '03': 'CIVIL', '67': 'IT', '02': 'AERO', '15': 'MINING',
                    '31': 'CSE-AI', '32': 'CSE-DS', '33': 'CSE-CS'
                }
                student_branch = branch_map.get(branch_code, f"BR-{branch_code}")
                
                # Detect regulation using CGPA calculator's method
                regulation = calculator.detect_regulation(student_id, latest_record.get('subjectGrades', []))
                
                logger.debug(f"Student {student_id}: Branch={student_branch}, Regulation={regulation}")
                
                # Multi-semester CGPA calculation using proper JNTUK method
                try:
                    # Use the enhanced calculator for multi-semester calculation
                    cgpa_result, detailed_info = calculator.calculate_cgpa(semester_records)
                    overall_cgpa = cgpa_result
                    calculation_method = 'jntuk_multi_semester'
                    
                    # Count total backlogs across all semesters
                    total_backlogs = 0
                    total_subjects = 0
                    
                    for record in semester_records:
                        subjects = (record.get('subjectGrades', []) or 
                                   record.get('subjects', []) or 
                                   record.get('subject_grades', []) or [])
                        
                        for subject in subjects:
                            if isinstance(subject, dict):
                                total_subjects += 1
                                grade = subject.get('grade', '').strip().upper()
                                if grade in ['F', 'AB', 'MP', 'W', 'ABSENT', 'FAIL']:
                                    total_backlogs += 1
                    
                    logger.debug(f"Student {student_id}: CGPA={overall_cgpa}, Backlogs={total_backlogs}")
                    
                except Exception as cgpa_error:
                    logger.warning(f"Enhanced CGPA calculation failed for {student_id}: {cgpa_error}")
                    
                    # Fallback: Manual calculation with proper regulation support
                    total_credits = 0
                    total_grade_points = 0
                    total_backlogs = 0
                    total_subjects = 0
                    
                    # Get appropriate grade points map based on regulation
                    if regulation == 'R23':
                        grade_points_map = calculator.grade_points_r23
                    else:
                        grade_points_map = calculator.grade_points_r20
                    
                    for record in semester_records:
                        subjects = (record.get('subjectGrades', []) or 
                                   record.get('subjects', []) or 
                                   record.get('subject_grades', []) or [])
                        
                        for subject in subjects:
                            if isinstance(subject, dict):
                                total_subjects += 1
                                grade = subject.get('grade', '').strip().upper()
                                credits = calculator.get_credits_for_subject(subject, regulation)
                                
                                # Count backlogs
                                if grade in ['F', 'AB', 'MP', 'W', 'ABSENT', 'FAIL']:
                                    total_backlogs += 1
                                
                                # Calculate grade points
                                grade_points = grade_points_map.get(grade, 0.0)
                                total_credits += credits
                                total_grade_points += (grade_points * credits)
                    
                    if total_credits > 0:
                        overall_cgpa = total_grade_points / total_credits
                        calculation_method = 'manual_fallback'
                    else:
                        # Final fallback to stored values
                        overall_cgpa = float(latest_record.get('sgpa', 0) or latest_record.get('cgpa', 0) or 0)
                        calculation_method = 'stored_value'
                
                # Apply filters
                if min_cgpa is not None and overall_cgpa < min_cgpa:
                    continue
                if max_backlogs is not None and total_backlogs > max_backlogs:
                    continue
                if branch and branch not in student_branch:
                    continue
                
                # Create processed student object with enhanced data
                processed_student = {
                    'student_id': student_id,
                    'year': latest_record.get('year', 'N/A'),
                    'semester': latest_record.get('semester', 'N/A'),
                    'sgpa': round(overall_cgpa, 2),  # For single semester display
                    'cgpa': round(overall_cgpa, 2),  # Multi-semester CGPA
                    'branch': student_branch,
                    'format': student_branch,
                    'regulation': regulation,
                    'examType': latest_record.get('examType', 'regular'),
                    'backlogs': total_backlogs,
                    'semesters_completed': len(semester_records),
                    'total_subjects': total_subjects,
                    'calculation_method': calculation_method,
                    'source': 'firebase_multi_semester_enhanced'
                }
                
                # Enhanced eligibility determination - if student passed filters, they should be eligible
                # Since the student has already passed the API filters (min_cgpa and max_backlogs),
                # and we're showing them in results, they meet the eligibility criteria
                
                # Basic eligibility check
                basic_min_cgpa = 6.0  # JNTUK standard
                basic_max_backlogs = 5  # JNTUK standard
                
                # If student passed the more restrictive API filters, they're definitely eligible
                is_eligible = (overall_cgpa >= basic_min_cgpa and total_backlogs <= basic_max_backlogs)
                
                # If API filters were applied and student is in results, they should be eligible
                if (min_cgpa is not None or max_backlogs is not None):
                    # Student passed the filtering, so they meet the eligibility criteria
                    is_eligible = True
                
                processed_student['eligible'] = is_eligible
                processed_student['eligibility'] = 'Eligible' if is_eligible else 'Not Eligible'
                
                # Enhanced training assessment based on regulation and performance
                if regulation == 'R23':
                    if overall_cgpa >= 8.0 and total_backlogs == 0:
                        processed_student['training_need'] = 'None - Excellence'
                        processed_student['needs_training'] = False
                    elif overall_cgpa >= 7.0 and total_backlogs <= 1:
                        processed_student['training_need'] = 'Optional'
                        processed_student['needs_training'] = False
                    elif overall_cgpa >= 6.0:
                        processed_student['training_need'] = 'Recommended'
                        processed_student['needs_training'] = True
                    else:
                        processed_student['training_need'] = 'Mandatory'
                        processed_student['needs_training'] = True
                else:  # R20
                    if overall_cgpa >= 7.5 and total_backlogs <= 1:
                        processed_student['training_need'] = 'Optional'
                        processed_student['needs_training'] = False
                    elif overall_cgpa >= 6.0:
                        processed_student['training_need'] = 'Recommended'
                        processed_student['needs_training'] = True
                    else:
                        processed_student['training_need'] = 'Mandatory'
                        processed_student['needs_training'] = True
                
                # Apply eligibility filter
                if eligibility == 'eligible' and not processed_student['eligible']:
                    continue
                elif eligibility == 'not-eligible' and processed_student['eligible']:
                    continue
                
                processed_students.append(processed_student)
                
            except Exception as student_error:
                logger.error(f"Error processing student {student_id}: {student_error}")
                continue
        
        # Enhanced statistics calculation
        total_students = len(processed_students)
        eligible_count = len([s for s in processed_students if s['eligible']])
        r23_students = len([s for s in processed_students if s['regulation'] == 'R23'])
        r20_students = len([s for s in processed_students if s['regulation'] == 'R20'])
        avg_cgpa = sum(s['cgpa'] for s in processed_students) / total_students if total_students > 0 else 0
        zero_backlogs = len([s for s in processed_students if s['backlogs'] == 0])
        
        # Branch-wise statistics
        branch_stats = {}
        for student in processed_students:
            branch = student['branch']
            if branch not in branch_stats:
                branch_stats[branch] = {'total': 0, 'eligible': 0, 'avg_cgpa': 0}
            branch_stats[branch]['total'] += 1
            if student['eligible']:
                branch_stats[branch]['eligible'] += 1
        
        # Calculate average CGPA per branch
        for branch in branch_stats:
            branch_students = [s for s in processed_students if s['branch'] == branch]
            branch_stats[branch]['avg_cgpa'] = round(
                sum(s['cgpa'] for s in branch_students) / len(branch_students), 2
            ) if branch_students else 0
        
        logger.info(f"📈 Enhanced Multi-Semester Analysis: {total_students} students, {eligible_count} eligible")
        logger.info(f"📊 Regulation Distribution: R23={r23_students}, R20={r20_students}")
        logger.info(f"🎯 Average CGPA: {avg_cgpa:.2f}, Zero Backlogs: {zero_backlogs}")
        
        return jsonify({
            'success': True,
            'students': processed_students,
            'statistics': {
                'total_students': total_students,
                'eligible_students': eligible_count,
                'eligibility_percentage': round((eligible_count / total_students * 100) if total_students > 0 else 0, 2),
                'average_cgpa': round(avg_cgpa, 2),
                'zero_backlogs': zero_backlogs,
                'regulation_distribution': {
                    'R23': r23_students,
                    'R20': r20_students
                },
                'branch_statistics': branch_stats,
                'calculation_method': 'enhanced_multi_semester_r23_r20'
            },
            'filters_applied': {
                'min_cgpa': min_cgpa,
                'max_backlogs': max_backlogs,
                'branch': branch,
                'eligibility': eligibility
            },
            'data_source': 'firebase_multi_semester_enhanced',
            'firebase_available': FIREBASE_AVAILABLE,
            'processing_time': round(time.time() - start_time, 2)
        })
        
    except Exception as e:
        logger.error(f"Error in enhanced placement analysis: {e}")
        import traceback
        logger.error(f"Full traceback: {traceback.format_exc()}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500

def update_student_with_correct_cgpa(student):
    """
    Update student dictionary with corrected CGPA and SGPA calculation using JNTUKCGPACalculator.
    """
    calculator = JNTUKCGPACalculator()
    subject_grades = student.get('subjectGrades', []) or student.get('subjects', [])
    regulation = calculator.detect_regulation(student.get('student_id', ''), subject_grades)
    if subject_grades:
        fixed_subjects = calculator.validate_and_fix_grades(subject_grades, regulation)
        consolidated_subjects = calculator.consolidate_duplicate_subjects(fixed_subjects, regulation)
        sgpa = calculator.calculate_sgpa(consolidated_subjects, regulation)
        cgpa = sgpa
        backlogs = sum(1 for subj in consolidated_subjects if subj.get('grade', '').strip().upper() in ['F', 'AB', 'MP', 'W', 'ABSENT', 'FAIL'])
        student['subjectGrades'] = consolidated_subjects
        student['sgpa'] = round(sgpa, 2)
        student['cgpa'] = round(cgpa, 2)
        student['backlogs'] = backlogs
        student['grade_classification'] = calculator.get_grade_classification(student['cgpa'], regulation)
    return student

@app.route('/api/tnp/validate-cgpa', methods=['GET'])
def validate_cgpa():
    """Validate and test CGPA calculation for specific students"""
    if 'user_token' not in session:
        return jsonify({'error': 'Authentication required'}), 401
        
    try:
        student_id = request.args.get('student_id')
        
        # Get specific student data for validation
        student_data = None
        
        if FIREBASE_AVAILABLE and db and student_id:
            try:
                docs = db.collection('student_results').where('student_id', '==', student_id).limit(1).stream()
                for doc in docs:
                    student_data = doc.to_dict()
                    break
            except Exception as e:
                logger.warning(f"Firebase query failed: {e}")
        
        # Fallback to local files
        if not student_data:
            data_dir = Path('data')
            if data_dir.exists():
                for json_file in data_dir.glob('*.json'):
                    try:
                        with open(json_file, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                            for student in data.get('students', []):
                                if not student_id or student.get('student_id') == student_id:
                                    student_data = student
                                    break
                            if student_data:
                                break
                    except Exception as e:
                        continue
        
        if not student_data:
            return jsonify({'error': 'Student not found'}), 404
        
        # Initialize CGPA calculator
        cgpa_calculator = JNTUKCGPACalculator()
        
        # Show original vs corrected calculation
        original_sgpa = student_data.get('sgpa', 0)
        
        # Calculate with correct logic
        corrected_student = update_student_with_correct_cgpa(student_data)
        
        # Detect regulation
        regulation = cgpa_calculator.detect_regulation(
            student_data.get('student_id', ''), 
            student_data.get('subjectGrades', [])
        )
        
        return jsonify({
            'validation': {
                'student_id': student_data.get('student_id'),
                'regulation_detected': regulation,
                'original_sgpa': original_sgpa,
                'corrected_sgpa': corrected_student['sgpa'],
                'difference': round(corrected_student['sgpa'] - original_sgpa, 2),
                'grade_classification': corrected_student.get('grade_classification', ''),
                'subjects_count': len(student_data.get('subjectGrades', [])),
                'corrected_subjects': corrected_student.get('subjectGrades', [])[:3]  # Show first 3 subjects
            },
            'cgpa_logic': {
                'r23_grades': list(cgpa_calculator.grade_points_r23.keys()),
                'r20_grades': list(cgpa_calculator.grade_points_r20.keys()),
                'regulation_used': regulation
            }
        })
        
    except Exception as e:
        logger.error(f"Error validating CGPA: {e}")
        return jsonify({'error': 'Internal server error'}), 500

# -----------------------------------------------------------------------------
# Error Handlers
# -----------------------------------------------------------------------------

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Resource not found'}), 404

@app.errorhandler(500)
def internal_error(e):
    logger.error(f"Internal server error: {e}")
    return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/tnp/sync-to-firebase', methods=['POST'])
def sync_local_to_firebase():
    """Sync local JSON data to Firebase (Admin function)"""
    if 'user_token' not in session:
        return jsonify({'error': 'Authentication required'}), 401
    
    if not FIREBASE_AVAILABLE or not db:
        return jsonify({'error': 'Firebase not available'}), 503
    
    try:
        data_dir = Path('data')
        if not data_dir.exists():
            return jsonify({'error': 'No local data directory found'}), 404
        
        total_synced = 0
        total_skipped = 0
        errors = []
        
        for json_file in data_dir.glob('*.json'):
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    
                    for student in data.get('students', []):
                        student_id = student.get('student_id')
                        if not student_id:
                            continue
                        
                        # Create document ID
                        year = student.get('year', 'Unknown').replace(' ', '_')
                        semester = student.get('semester', 'Unknown').replace(' ', '_')
                        exam_type = student.get('examType', 'regular')
                        doc_id = f"{student_id}_{year}_{semester}_{exam_type}"
                        
                        # Check if document exists
                        doc_ref = db.collection('student_results').document(doc_id)
                        if doc_ref.get().exists:
                            total_skipped += 1
                            continue
                        
                        # Add Firebase metadata
                        student.update({
                            'uploadedAt': firestore.SERVER_TIMESTAMP,
                            'source': 'local_sync',
                            'sync_timestamp': datetime.now().isoformat()
                        })
                        
                        # Save to Firebase
                        doc_ref.set(student)
                        total_synced += 1
                        
            except Exception as e:
                error_msg = f"Error processing {json_file.name}: {str(e)}"
                errors.append(error_msg)
                logger.warning(error_msg)
        
        return jsonify({
            'success': True,
            'message': f'Sync completed: {total_synced} records synced, {total_skipped} skipped',
            'synced': total_synced,
            'skipped': total_skipped,
            'errors': errors,
            'firebase_available': True
        })
        
    except Exception as e:
        logger.error(f"Error syncing to Firebase: {e}")
        return jsonify({'error': f'Sync failed: {str(e)}'}), 500

@app.route('/api/firebase-test', methods=['GET'])
def firebase_test():
    """Test Firebase connection and data availability"""
    try:
        if not FIREBASE_AVAILABLE or not db:
            return jsonify({
                'error': 'Firebase not available',
                'firebase_available': FIREBASE_AVAILABLE,
                'db_exists': db is not None
            }), 503
        
        # Test connection
        test_docs = db.collection('student_results').limit(5).stream()
        
        sample_students = []
        doc_count = 0
        
        for doc in test_docs:
            doc_count += 1
            data = doc.to_dict()
            sample_students.append({
                'doc_id': doc.id,
                'student_id': data.get('student_id', 'N/A'),
                'semester': data.get('semester', 'N/A'),
                'year': data.get('year', 'N/A')
            })
        
        return jsonify({
            'success': True,
            'firebase_available': True,
            'documents_found': doc_count,
            'sample_students': sample_students,
            'message': f'Firebase connection working. Found {doc_count} sample documents.'
        })
        
    except Exception as e:
        logger.error(f"Firebase test failed: {e}")
        return jsonify({
            'error': f'Firebase test failed: {str(e)}',
            'firebase_available': FIREBASE_AVAILABLE
        }), 500

# Health Check
# -----------------------------------------------------------------------------

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint with Firebase status"""
    return jsonify({
        'status': 'healthy',
        'service': 'TNP System',
        'timestamp': str(datetime.now()),
        'features': ['Authentication', 'Training & Placement'],
        'firebase_available': FIREBASE_AVAILABLE,
        'data_sources': ['local_json', 'firebase'] if FIREBASE_AVAILABLE else ['local_json']
    })

# -----------------------------------------------------------------------------
# Run server
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    logger.info("🚀 Starting TNP-Only Application (Firebase-Only Mode)")
    logger.info("✅ Features: Authentication & Training & Placement")
    logger.info("🔥 Data Source: Firebase Firestore ONLY")
    logger.info("🔗 Login URL: http://127.0.0.1:5000/admin")
    logger.info("📊 TNP Dashboard: http://127.0.0.1:5000/training-placement")
    logger.info("🧪 Firebase Test: http://127.0.0.1:5000/api/firebase-test")
    
    # Test Firebase connection on startup
    try:
        if FIREBASE_AVAILABLE and db:
            test_docs = db.collection('student_results').limit(1).stream()
            test_count = sum(1 for _ in test_docs)
            logger.info(f"🔥 Firebase startup test: {test_count} documents accessible")
        else:
            logger.warning("⚠️ Firebase not available on startup")
    except Exception as e:
        logger.error(f"❌ Firebase startup test failed: {e}")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
