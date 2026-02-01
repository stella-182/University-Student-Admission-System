# ============================================================================
# ENROLLMENT.PY
# This file contains the Enrollment class for managing student enrollments
# ============================================================================

# Import datetime module to get current date and time
from datetime import datetime


class Enrollment:
    """
    Enrollment class - Manages student enrollment information
    
    This class demonstrates ENCAPSULATION by using private attributes (double underscores)
    """
    
    # Class variable to keep track of enrollment count and generate unique IDs
    enrollment_counter = 5000
    
    def __init__(self, student_id, course, admission_status, existing_enrollments=None):
        """
        Constructor for Enrollment class
        
        Args:
            student_id (str): The ID of the student enrolling
            course (str): The course the student is enrolling in
            admission_status (str): The admission status (e.g., "Approved")
            existing_enrollments (list): List of existing enrollments from saved data
        """
        # Update counter from saved data BEFORE creating new enrollment
        if existing_enrollments:
            for enr in existing_enrollments:
                enr_id = enr.get('enrollment_id', 'ENR5000')
                try:
                    num = int(enr_id.replace('ENR', ''))
                    if num > Enrollment.enrollment_counter:
                        Enrollment.enrollment_counter = num
                except ValueError:
                    pass
        
        # Increment counter to get next enrollment number
        Enrollment.enrollment_counter += 1
        
        # Private attributes (ENCAPSULATION) - cannot be accessed directly outside class
        self.__enrollment_id = f"ENR{Enrollment.enrollment_counter}"  # Unique ID like ENR5001
        self.__student_id = student_id
        self.__course = course
        self.__enrollment_date = datetime.now().strftime("%Y-%m-%d")  # Current date in YYYY-MM-DD format
        self.__admission_status = admission_status
    
    def generate_admission(self):
        """
        Generates admission for the student if their application is approved
        
        Returns:
            bool: True if enrollment was generated, False otherwise
        """
        # Check if admission status is approved
        if self.__admission_status == "Approved":
            # Print success message with enrollment details
            print(f"\n✓ Enrollment {self.__enrollment_id} generated successfully!")
            print(f"   Student ID: {self.__student_id}")
            print(f"   Course: {self.__course}")
            print(f"   Enrollment Date: {self.__enrollment_date}")
            return True
        else:
            # Print error message if application not approved
            print("\n✗ Cannot generate enrollment. Application not approved.")
            return False
    
    def to_dict(self):
        """
        Converts Enrollment object to dictionary for JSON storage
        
        Returns:
            dict: Dictionary containing enrollment data
        """
        return {
            'enrollment_id': self.__enrollment_id,
            'student_id': self.__student_id,
            'course': self.__course,
            'enrollment_date': self.__enrollment_date,
            'admission_status': self.__admission_status
        }

