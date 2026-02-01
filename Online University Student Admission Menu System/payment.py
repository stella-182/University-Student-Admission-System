# ============================================================================
# PAYMENT.PY
# This file contains the Payment class for managing student payments
# ============================================================================

# Import datetime module to get current date and time for payment records
from datetime import datetime


class Payment:
    """
    Payment class - Manages payment information for student fees
    
    This class demonstrates ENCAPSULATION by using private attributes (double underscores)
    """
    
    # Class variable to keep track of payment count and generate unique IDs
    payment_counter = 2000
    
    def __init__(self, student_id, amount, existing_payments=None):
        """
        Constructor for Payment class
        
        Args:
            student_id (str): The ID of the student making payment
            amount (float): The payment amount in dollars
            existing_payments (list): List of existing payments from saved data
        """
        # Update counter from saved data BEFORE creating new payment
        if existing_payments:
            for pay in existing_payments:
                pay_id = pay.get('payment_id', 'PAY2000')
                try:
                    num = int(pay_id.replace('PAY', ''))
                    if num > Payment.payment_counter:
                        Payment.payment_counter = num
                except ValueError:
                    pass
        
        # Increment counter to get next payment number
        Payment.payment_counter += 1
        
        # Private attributes (ENCAPSULATION) - cannot be accessed directly outside class
        self.__payment_id = f"PAY{Payment.payment_counter}"  # Unique ID like PAY2001
        self.__student_id = student_id
        self.__amount = amount
        self.__payment_status = "Pending"  # Initial status when payment is created
        self.__payment_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Current date and time
    
    def make_payment(self):
        """
        Processes the payment and updates status to 'Processing'
        
        Returns:
            bool: True indicating payment was processed successfully
        """
        # Print success message with payment details
        print(f"\n✓ Payment of ${self.__amount} processed successfully!")
        print(f"   Payment ID: {self.__payment_id}")
        print(f"   Date: {self.__payment_date}")
        
        # Update payment status
        self.__payment_status = "Processing"
        return True
    
    def get_payment_id(self):
        """
        Get the payment ID
        
        Returns:
            str: The payment ID
        """
        return self.__payment_id
    
    def get_student_id(self):
        """
        Get the student ID associated with this payment
        
        Returns:
            str: The student ID
        """
        return self.__student_id
    
    def to_dict(self):
        """
        Converts Payment object to dictionary for JSON storage
        
        Returns:
            dict: Dictionary containing payment data
        """
        return {
            'payment_id': self.__payment_id,
            'student_id': self.__student_id,
            'amount': self.__amount,
            'payment_status': self.__payment_status,
            'payment_date': self.__payment_date
        }

