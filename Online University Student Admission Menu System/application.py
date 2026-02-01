# ============================================================================
# APPLICATION.PY
# This file contains the Application class for managing student applications
# ============================================================================

# Import datetime module to get current date and time for application records
from datetime import datetime


class Application:
    """
    Application class - Manages student application forms
    
    This class demonstrates ENCAPSULATION by using private attributes (double underscores)
    """
    
    # Class variable to keep track of application count and generate unique IDs
    # Initialize with a value that will be updated from data file
    application_counter = 1000
    
    def __init__(self, student_id, course, existing_counter=1000):
        """
        Constructor for Application class
        
        Args:
            student_id (str): The ID of the student submitting the application
            course (str): The course the student is applying for
            existing_counter (int): The current counter value from saved data
        """
        # Use the highest counter from saved data or current counter
        if existing_counter > Application.application_counter:
            Application.application_counter = existing_counter
        
        # Increment counter to get next application number
        Application.application_counter += 1
        
        # Private attributes (ENCAPSULATION) - cannot be accessed directly outside class
        self.__application_id = f"APP{Application.application_counter}"  # Unique ID like APP1001
        self.__student_id = student_id
        self.__course = course
        self.__status = "Pending"  # Initial status when application is created
        self.__submission_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Current date and time
    
    def submit_application(self):
        """
        Submits the application and displays confirmation message
        
        Returns:
            bool: True indicating application was submitted successfully
        """
        # Print success message with application details
        print(f"\n✓ Application {self.__application_id} submitted successfully!")
        print(f"   Course: {self.__course}")
        print(f"   Date: {self.__submission_date}")
        return True
    
    def validate_application(self):
        """
        Validates that required fields are filled in
        
        Returns:
            bool: True if valid, False otherwise
        """
        # Check if course and student_id are provided
        if self.__course and self.__student_id:
            return True
        return False
    
    def get_application_id(self):
        """
        Get the application ID
        
        Returns:
            str: The application ID
        """
        return self.__application_id
    
    def get_student_id(self):
        """
        Get the student ID associated with this application
        
        Returns:
            str: The student ID
        """
        return self.__student_id
    
    def get_course(self):
        """
        Get the course applied for
        
        Returns:
            str: The course name
        """
        return self.__course
    
    def get_status(self):
        """
        Get the current status of the application
        
        Returns:
            str: The application status (e.g., "Pending", "Approved")
        """
        return self.__status
    
    def to_dict(self):
        """
        Converts Application object to dictionary for JSON storage
        
        Returns:
            dict: Dictionary containing application data
        """
        return {
            'application_id': self.__application_id,
            'student_id': self.__student_id,
            'course': self.__course,
            'status': self.__status,
            'submission_date': self.__submission_date
        }
    
    @classmethod
    def update_counter_from_data(cls, applications):
        """
        Update the application counter from saved data
        
        This ensures unique IDs even when the application restarts
        
        Args:
            applications (list): List of application dictionaries from JSON
        """
        if applications:
            # Find the highest application number in the saved data
            for app in applications:
                app_id = app.get('application_id', 'APP1000')
                # Extract the number from APP1001 -> 1001
                try:
                    num = int(app_id.replace('APP', ''))
                    if num > cls.application_counter:
                        cls.application_counter = num
                except ValueError:
                    pass

