# ============================================================================
# MAIN.PY
# This is the main entry point for the University Admission System
# ============================================================================

# Import MenuController and MenuState from menu_state module
from menu_state import MenuController, MenuState
from main_menu import MainMenu


# ============================================================================
# MAIN PROGRAM START
# ============================================================================
if __name__ == "__main__":
    """
    This is the main entry point of the application.
    When main.py is run directly (not imported), this code executes.
    """
    
    # Print welcome banner
    print("\n" + "=" * 60)
    print("  WELCOME TO UNIVERSITY ADMISSION SYSTEM")
    print("=" * 60)
    
    # Wait for user to press Enter before starting
    input("\nPress Enter to start...")
    
    # Create the MenuController with MainMenu as the starting state
    # This starts the application loop
    app = MenuController(MainMenu())
    app.start()

