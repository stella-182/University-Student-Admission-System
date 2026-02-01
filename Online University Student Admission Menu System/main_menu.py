# ============================================================================
# MAIN_MENU.PY
# This file contains the MainMenu class - the entry point of the application
# ============================================================================

# Import MenuState from menu_state module
from menu_state import MenuState
# Import Student and StudentMenu from student module
from student import Student, StudentMenu
# Import Admin and AdminMenu from admin module
from admin import Admin, AdminMenu


class MainMenu(MenuState):
    """
    Main Menu - The entry point of the University Admission System
    
    This class demonstrates POLYMORPHISM - it overrides the abstract run() method
    from MenuState to provide specific behavior for the main menu.
    """
    
    def __init__(self):
        """
        Constructor for MainMenu
        Loads existing data from JSON file
        """
        # Load admission data (students, applications, etc.)
        self.data = self.load_data()
    
    def run(self):
        """
        Display the main menu and handle user choices
        
        POLYMORPHISM - Overriding the abstract method from MenuState
        
        Returns:
            MenuState: The next menu state based on user choice
        """
        # Clear screen for better readability
        self.clear_screen()
        
        # Display main menu options
        print("=" * 60)
        print("  ONLINE UNIVERSITY ADMISSION SYSTEM")
        print("=" * 60)
        print("1. Register as New Student")
        print("2. Student Login")
        print("3. Admin Login")
        print("4. Exit")
        print("=" * 60)
        
        # Get user input
        choice = input("\nEnter your choice: ").strip()
        
        # Handle user choice
        if choice == '1':
            return self.register_student()
        elif choice == '2':
            return self.student_login()
        elif choice == '3':
            return self.admin_login()
        elif choice == '4':
            return None  # None exits the application loop
        else:
            # Invalid choice - show error and return to same menu
            input("\n✗ Invalid choice. Press Enter to try again...")
            return self
    
    def student_login(self):
        """
        Handle student login functionality
        
        Returns:
            MenuState: StudentMenu if login successful, MainMenu otherwise
        """
        print("\n--- STUDENT LOGIN ---")
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()
        
        # Search for username in students data
        for student_data in self.data['students']:
            if student_data['username'] == username:
                # Recreate Student object from saved data
                student = Student(
                    student_data['user_id'],
                    student_data['username'],
                    password,
                    student_data['student_id'],
                    student_data['age'],
                    student_data['nationality'],
                    student_data['course']
                )
                # Restore saved status values
                student.set_admission_status(student_data['admission_status'])
                student.set_fee_status(student_data['fee_status'])
                
                # Verify password
                if student.verify_password(password):
                    print(f"\n✓ Login successful! Welcome {username}!")
                    input("Press Enter to continue...")
                    # Transition to student menu
                    return StudentMenu(student)
                else:
                    print("\n✗ Invalid password!")
                    input("Press Enter to try again...")
                    return self
        
        # Username not found
        print("\n✗ Username not found!")
        input("Press Enter to try again...")
        return self
    
    def admin_login(self):
        """
        Handle admin login functionality
        
        Returns:
            MenuState: AdminMenu if credentials correct, MainMenu otherwise
        """
        print("\n--- ADMIN LOGIN ---")
        username = input("Enter admin username: ").strip()
        password = input("Enter admin password: ").strip()
        
        # Check default admin credentials
        if username == "admin" and password == "admin123":
            # Create admin object
            admin = Admin("ADM001", "admin", "admin123", "ADM001")
            print(f"\n✓ Admin login successful!")
            input("Press Enter to continue...")
            # Transition to admin menu
            return AdminMenu(admin)
        else:
            print("\n✗ Invalid admin credentials!")
            input("Press Enter to try again...")
            return self
    
    def register_student(self):
        """
        Handle new student registration
        
        Returns:
            MenuState: MainMenu (stay on main menu after registration)
        """
        print("\n" + "=" * 60)
        print("  STUDENT REGISTRATION")
        print("=" * 60)
        
        # Get registration details from user
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()
        age = input("Enter age: ").strip()
        nationality = input("Enter nationality: ").strip()
        course = input("Enter desired course: ").strip()
        
        # Generate unique IDs
        student_id = f"STU{len(self.data['students']) + 1001}"
        user_id = f"USR{len(self.data['students']) + 1}"
        
        # Create new Student object
        student = Student(
            user_id=user_id,
            username=username,
            password=password,
            student_id=student_id,
            age=age,
            nationality=nationality,
            course=course
        )
        
        # Save student to data
        self.data['students'].append(student.to_dict())
        self.save_data(self.data)
        
        # Show confirmation
        print(f"\n✓ Registration successful! Your Student ID is: {student_id}")
        input("\nPress Enter to continue...")
        return self

