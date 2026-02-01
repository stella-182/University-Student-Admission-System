# ============================================================================
# ADMIN.PY
# This file contains Admin and AdminMenu classes for administrative functions
# ============================================================================

# Import MenuState from menu_state module
from menu_state import MenuState
# Import User from student module (Admin inherits from User)
from student import User


# ============================================================================
# ADMIN CLASS (Derived from User)
# ============================================================================
class Admin(User):
    """
    Admin class - Inherits from User
    
    INHERITANCE: Admin inherits all attributes and methods from User class
    The super() function is used to call the parent class constructor.
    """
    
    def __init__(self, user_id, username, password, admin_id):
        """
        Constructor for Admin class
        
        Args:
            user_id (str): User ID (from User class)
            username (str): Username (from User class)
            password (str): Password (from User class)
            admin_id (str): Unique admin identifier
        """
        # Call parent class constructor using super()
        super().__init__(user_id, username, password)
        
        # Admin-specific private attribute
        self.__admin_id = admin_id
    
    def get_admin_id(self):
        """
        Get the admin ID
        
        Returns:
            str: The admin ID
        """
        return self.__admin_id


# ============================================================================
# ADMIN MENU CLASS (Menu State)
# ============================================================================
class AdminMenu(MenuState):
    """
    Admin Menu State - Handles administrative operations
    
    POLYMORPHISM: This class overrides the run() method from MenuState.
    The same method name behaves differently in different menu classes.
    """
    
    def __init__(self, admin):
        """
        Constructor for AdminMenu
        
        Args:
            admin (Admin): The logged-in admin object
        """
        self.admin = admin
        self.data = self.load_data()
    
    def run(self):
        """
        Display admin menu and handle user choices
        
        POLYMORPHISM - Overriding abstract method from MenuState
        
        Returns:
            MenuState: The next menu state based on user choice
        """
        self.clear_screen()
        print("=" * 60)
        print(f"  ADMIN MENU - Welcome {self.admin.get_username()}!")
        print("=" * 60)
        print("1. Review Applications")
        print("2. Confirm Payments")
        print("3. View All Students")
        print("4. Approve Student Admission")
        print("5. Generate Enrollment")
        print("6. Logout")
        print("=" * 60)
        
        choice = input("\nEnter your choice: ").strip()
        
        # Handle user choice
        if choice == '1':
            return self.review_applications()
        elif choice == '2':
            return self.confirm_payments()
        elif choice == '3':
            return self.view_students()
        elif choice == '4':
            return self.approve_student()
        elif choice == '5':
            return self.generate_enrollment()
        elif choice == '6':
            self.admin.logout()
            from main import MainMenu
            return MainMenu()
        else:
            input("\n✗ Invalid choice. Press Enter to try again...")
            return self
    
    def review_applications(self):
        """
        Review and approve pending student applications
        
        Returns:
            AdminMenu: Stay on admin menu
        """
        print("\n" + "=" * 60)
        print("  PENDING APPLICATIONS")
        print("=" * 60)
        
        # Filter pending applications
        pending = [app for app in self.data['applications'] if app['status'] == 'Pending']
        
        if not pending:
            print("\nNo pending applications.")
        else:
            # Display all pending applications
            for app in pending:
                print(f"\nApplication ID: {app['application_id']}")
                print(f"Student ID: {app['student_id']}")
                print(f"Course: {app['course']}")
                print(f"Status: {app['status']}")
            
            print("\n" + "-" * 60)
            app_id = input("\nEnter Application ID to approve (or 'skip'): ").strip()
            
            if app_id != 'skip':
                # Find and approve the application
                for app in self.data['applications']:
                    if app['application_id'] == app_id:
                        app['status'] = 'Approved'
                        
                        # Update student's admission status
                        for student in self.data['students']:
                            if student['student_id'] == app['student_id']:
                                student['admission_status'] = 'Approved'
                                break
                        
                        self.save_data(self.data)
                        print(f"\n✓ Application {app_id} approved!")
                        break
        
        input("\nPress Enter to continue...")
        return self
    
    def confirm_payments(self):
        """
        Confirm pending student payments
        
        Returns:
            AdminMenu: Stay on admin menu
        """
        from payment import Payment
        
        print("\n" + "=" * 60)
        print("  PENDING PAYMENTS")
        print("=" * 60)
        
        # Filter payments that need confirmation
        pending = [p for p in self.data['payments'] if p['payment_status'] != 'Confirmed']
        
        if not pending:
            print("\nNo pending payments.")
        else:
            # Display all pending payments
            for payment in pending:
                print(f"\nPayment ID: {payment['payment_id']}")
                print(f"Student ID: {payment['student_id']}")
                print(f"Amount: ${payment['amount']}")
                print(f"Status: {payment['payment_status']}")
            
            print("\n" + "-" * 60)
            pay_id = input("\nEnter Payment ID to confirm (or 'skip'): ").strip()
            
            if pay_id != 'skip':
                # Find and confirm the payment
                for payment in self.data['payments']:
                    if payment['payment_id'] == pay_id:
                        payment['payment_status'] = 'Confirmed'
                        
                        # Update student's fee status
                        for student in self.data['students']:
                            if student['student_id'] == payment['student_id']:
                                student['fee_status'] = 'Paid'
                                break
                        
                        self.save_data(self.data)
                        print(f"\n✓ Payment {pay_id} confirmed!")
                        break
        
        input("\nPress Enter to continue...")
        return self
    
    def view_students(self):
        """
        Display all registered students
        
        Returns:
            AdminMenu: Stay on admin menu
        """
        print("\n" + "=" * 60)
        print("  ALL STUDENTS")
        print("=" * 60)
        
        if not self.data['students']:
            print("\nNo students registered.")
        else:
            # Display each student's information
            for student in self.data['students']:
                print(f"\nStudent ID: {student['student_id']}")
                print(f"Username: {student['username']}")
                print(f"Course: {student['course']}")
                print(f"Admission Status: {student['admission_status']}")
                print(f"Fee Status: {student['fee_status']}")
        
        input("\nPress Enter to continue...")
        return self
    
    def approve_student(self):
        """
        Approve/admit a student's admission status
        
        This allows the admin to directly change a student's admission status
        to "Approved" even without a pending application.
        
        Returns:
            AdminMenu: Stay on admin menu
        """
        print("\n" + "=" * 60)
        print("  APPROVE STUDENT ADMISSION")
        print("=" * 60)
        
        # Display all students with their current admission status
        print("\nAll Students:")
        for student in self.data['students']:
            print(f"  - {student['student_id']}: {student['username']} ({student['course']}) - Status: {student['admission_status']}")
        
        print("\n" + "-" * 60)
        student_id = input("\nEnter Student ID to approve (or 'skip'): ").strip()
        
        if student_id != 'skip':
            # Find and approve the student
            for student in self.data['students']:
                if student['student_id'] == student_id:
                    student['admission_status'] = 'Approved'
                    self.save_data(self.data)
                    print(f"\n✓ Student {student_id} admission approved!")
                    break
            else:
                # Student not found
                print(f"\n✗ Student ID {student_id} not found!")
        
        input("\nPress Enter to continue...")
        return self
    
    def generate_enrollment(self):
        """
        Generate enrollment for approved students
        
        Returns:
            AdminMenu: Stay on admin menu
        """
        from enrollment import Enrollment
        
        print("\n--- GENERATE ENROLLMENT ---")
        
        student_id = input("Enter Student ID: ").strip()
        
        # Find the student
        student_data = None
        for s in self.data['students']:
            if s['student_id'] == student_id:
                student_data = s
                break
        
        if student_data:
            # Create enrollment object with existing enrollments for counter
            enrollment = Enrollment(
                student_id,
                student_data['course'],
                student_data['admission_status'],
                self.data['enrollments']  # Pass existing data for counter
            )
            
            # Generate admission if approved
            if enrollment.generate_admission():
                self.data['enrollments'].append(enrollment.to_dict())
                self.save_data(self.data)
        else:
            print(f"\n✗ Student ID {student_id} not found!")
        
        input("\nPress Enter to continue...")
        return self

