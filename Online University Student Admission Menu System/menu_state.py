# ============================================================================
# MENU_STATE.PY
# This file contains the abstract MenuState class and MenuController
# ============================================================================

# Import ABC (Abstract Base Class) and abstractmethod for creating abstract classes
from abc import ABC, abstractmethod
import json
import os


class MenuState(ABC):
    """
    Abstract Base Class for all menu states
    
    This class demonstrates ABSTRACTION - it defines the interface (what methods)
    that all menu states must have, but doesn't provide the implementation.
    
    ABSTRACTION: We hide the implementation details and only show essential features
    """
    
    @abstractmethod
    def run(self):
        """
        Abstract method that each menu state must implement
        
        This method displays menu options and returns the next MenuState object
        (which represents which menu to show next)
        
        Returns:
            MenuState: The next menu state to display, or None to exit
        """
        pass
    
    def clear_screen(self):
        """Clear the terminal screen for better readability"""
        print("\n" * 2)
    
    @staticmethod
    def load_data():
        """
        Load admission data from JSON file
        
        This is a static method - it can be called without creating an object
        
        Returns:
            dict: Dictionary containing students, applications, enrollments, and payments
        """
        # Check if the JSON file exists
        if os.path.exists('admission_data.json'):
            # Open and read the JSON file
            with open('admission_data.json', 'r') as f:
                return json.load(f)
        
        # Return empty data structure if file doesn't exist
        return {
            'students': [],
            'applications': [],
            'enrollments': [],
            'payments': []
        }
    
    @staticmethod
    def save_data(data):
        """
        Save admission data to JSON file
        
        Args:
            data (dict): Dictionary containing students, applications, enrollments, and payments
        """
        # Open and write data to JSON file with pretty formatting (indent=4)
        with open('admission_data.json', 'w') as f:
            json.dump(data, f, indent=4)


class MenuController:
    """
    Main Controller class - Manages menu transitions
    
    This class demonstrates POLYMORPHISM - the run() method behaves differently
    depending on which MenuState object is currently active.
    
    This is the STATE DESIGN PATTERN - the behavior changes based on the current state
    """
    
    def __init__(self, initial_state: MenuState):
        """
        Constructor for MenuController
        
        Args:
            initial_state (MenuState): The starting menu state
        """
        # Store the current state
        self.current_state = initial_state
    
    def start(self):
        """
        Start the main application loop
        
        This method keeps running until current_state becomes None
        The run() method returns the next state to transition to
        """
        # State-Driven Loop - POLYMORPHISM in action!
        # Each state's run() method returns the next menu state
        while self.current_state is not None:
            # Polymorphism: run() behaves differently based on the state object type
            self.current_state = self.current_state.run()
        
        # Print goodbye message when loop ends (user selected exit)
        print("\n" + "=" * 60)
        print("  Thank you for using University Admission System!")
        print("  Goodbye!")
        print("=" * 60 + "\n")

