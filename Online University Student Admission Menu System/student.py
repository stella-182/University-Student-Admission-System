# ============================================================================
# STUDENT.PY
# This file contains User, Student, and StudentMenu classes
# ============================================================================

# Import MenuState from menu_state module
from menu_state import MenuState


# ============================================================================
# USER CLASS (Base Class)
# ============================================================================
class User:
    """
    Base User class - Demonstrates ENCAPSULATION
    
    ENCAPSULATION: Private attributes (with double underscores) cannot be accessed
    directly from outside the class. This protects data from unauthorized access.
    
    This is the BASE CLASS that Student and Admin inherit from.
    INHERITANCE: Student and Admin classes inherit from this class.
    """
    
    def __init__(self, user_id, username, password):
        """
        Constructor for User class
        
        Args:
            user_id (str): Unique user identifier
            username (str): Username for login
            password (str): Password for authentication
        """
        # Private attributes - ENCAPSULATION (prefixed with double underscore)
        self.__user_id = user_id
        self.__username = username
        self.__password = password
    
    # Getter methods - ENCAPSULATION (provide controlled access to private data)
    def get_user_id(self):
        """Get the user ID"""
        return self.__user_id
    
    def get_username(self):
        """Get the username"""
        return self.__username
    
    def verify_password(self, password):
        """
        Verify if the provided password matches
        
        Args:
            password (str): Password to verify
            
        Returns:
            bool: True if password matches, False otherwise
        """
        return self.__password == password
    
    def logout(self):
        """Display logout message"""
        print(f"\n✓ {self.__username} logged out successfully!")


# ============================================================================
# STUDENT CLASS (Derived from User)
# ============================================================================
class Student(User):
    """
    Student class - Inherits from User
    
    INHERITANCE: Student inherits all attributes and methods from User class
    The super() function is used to call the parent class constructor.
    """
    
    def __init__(self, user_id, username, password, student_id, age, nationality, course):
        """
        Constructor for Student class
        
        Args:
            user_id (str): User ID (from User class)
            username (str): Username (from User class)
            password (str): Password (from User class)
            student_id (str): Unique student identifier
            age (str): Student's age
            nationality (str): Student's nationality
            course (str): Course the student is enrolled in
        """
        # Call parent class constructor using super()
        super().__init__(user_id, username, password)
        
        # Student-specific private attributes
        self.__student_id = student_id
        self.__age = age
        self.__nationality = nationality
        self.__course = course
        self.__admission_status = "Pending"  # Default status
        self.__fee_status = "Unpaid"  # Default status
    
    # Getter and Setter methods - ENCAPSULATION (controlled access to private data)
    def get_student_id(self):
        """Get the student ID"""
        return self.__student_id
    
    def get_course(self):
        """Get the enrolled course"""
        return self.__course
    
    def set_course(self, course):
        """Set/update the enrolled course"""
        self.__course = course
    
    def get_admission_status(self):
        """Get the admission status"""
        return self.__admission_status
    
    def set_admission_status(self, status):
        """Set/update the admission status"""
        self.__admission_status = status
    
    def get_fee_status(self):
        """Get the fee status"""
        return self.__fee_status
    
    def set_fee_status(self, status):
        """Set/update the fee status"""
        self.__fee_status = status
    
    def register(self, course):
        """
        Register for a course
        
        Args:
            course (str): Course to register for
            
        Returns:
            bool: True if registration successful
        """
        self.__course = course
        print(f"\n✓ Successfully registered for {course}")
        return True
    
    def to_dict(self):
        """
        Convert Student object to dictionary for JSON storage
        
        Returns:
            dict: Dictionary containing all student data
        """
        return {
            'user_id': self.get_user_id(),
            'username': self.get_username(),
            'student_id': self.__student_id,
            'age': self.__age,
            'nationality': self.__nationality,
            'course': self.__course,
            'admission_status': self.__admission_status,
            'fee_status': self.__fee_status
        }


# ============================================================================
# STUDENT MENU CLASS (Menu State)
# ============================================================================
class StudentMenu(MenuState):
    """
    Student Menu State - Handles student-specific operations
    
    POLYMORPHISM: This class overrides the run() method from MenuState.
    The same method name behaves differently in different menu classes.
    """
    
    def __init__(self, student):
        """
        Constructor for StudentMenu
        
        Args:
            student (Student): The logged-in student object
        """
        self.student = student
        self.data = self.load_data()
    
    def run(self):
        """
        Display student menu and handle user choices
        
        POLYMORPHISM - Overriding abstract method from MenuState
        
        Returns:
            MenuState: The next menu state based on user choice
        """
        self.clear_screen()
        print("=" * 60)
        print(f"  STUDENT MENU - Welcome {self.student.get_username()}!")
        print("=" * 60)
        print("1. Register for Course")
        print("2. Submit Application")
        print("3. Check Admission Status")
        print("4. Check Fee Status")
        print("5. Make Payment")
        print("6. Logout")
        print("=" * 60)
        
        choice = input("\nEnter your choice: ").strip()
        
        # Handle user choice
        if choice == '1':
            return self.register_course()
        elif choice == '2':
            return self.submit_application()
        elif choice == '3':
            return self.check_admission()
        elif choice == '4':
            return self.check_fee()
        elif choice == '5':
            return self.make_payment()
        elif choice == '6':
            self.student.logout()
            from main import MainMenu
            return MainMenu()
        else:
            input("\n✗ Invalid choice. Press Enter to try again...")
            return self
    
    def register_course(self):
        """Handle course registration"""
        print("\n--- COURSE REGISTRATION ---")
        course = input("Enter course name: ")
        self.student.register(course)
        
        # Update student data
        for s in self.data['students']:
            if s['student_id'] == self.student.get_student_id():
                s['course'] = course
                break
        self.save_data(self.data)
        
        input("\nPress Enter to continue...")
        return self
    
    def submit_application(self):
        """Handle application submission"""
        from application import Application
        
        print("\n--- SUBMIT APPLICATION ---")
        
        # Pass existing applications to get unique ID
        app = Application(
            self.student.get_student_id(),
            self.student.get_course(),
            self.data['applications']  # Pass existing data for counter
        )
        
        if app.validate_application():
            app.submit_application()
            self.data['applications'].append(app.to_dict())
            self.save_data(self.data)
        else:
            print("\n✗ Application validation failed!")
        
        input("\nPress Enter to continue...")
        return self
    
    def check_admission(self):
        """Display admission status"""
        print(f"\n--- ADMISSION STATUS ---")
        print(f"Status: {self.student.get_admission_status()}")
        input("\nPress Enter to continue...")
        return self
    
    def check_fee(self):
        """Display fee status"""
        print(f"\n--- FEE STATUS ---")
        print(f"Status: {self.student.get_fee_status()}")
        input("\nPress Enter to continue...")
        return self
    
    def make_payment(self):
        """Handle payment processing"""
        from payment import Payment
        
        print("\n--- MAKE PAYMENT ---")
        try:
            amount = float(input("Enter payment amount: $"))
            payment = Payment(self.student.get_student_id(), amount, self.data['payments'])
            payment.make_payment()
            
            # Save payment data
            self.data['payments'].append(payment.to_dict())
            self.student.set_fee_status("Processing")
            
            # Update student data
            for s in self.data['students']:
                if s['student_id'] == self.student.get_student_id():
                    s['fee_status'] = "Processing"
                    break
            
            self.save_data(self.data)
        except ValueError:
            print("\n✗ Invalid amount!")
        
        input("\nPress Enter to continue...")
        return self

