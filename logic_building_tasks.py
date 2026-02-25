"""
Data Science Internship - Logic Building Tasks
February 2026

This script contains the solutions for the 5 logic building tasks.
"""

def task1_login_check():
    """
    Task 1: User Login Check
    Checks whether the provided login credentials match the required ones.
    """
    print("--- Task 1: User Login Check ---")
    username = "admin"
    password = "1234"
    
    # Check if both username and password match
    if username == "admin" and password == "1234":
        print("Login Successful")
    else:
        print("Invalid Credentials")
    print()

def task2_pass_fail_analyzer():
    """
    Task 2: Pass / Fail Analyzer
    Analyzes student results and counts passes and fails.
    """
    print("--- Task 2: Pass / Fail Analyzer ---")
    marks = [45, 78, 90, 33, 60]
    
    pass_count = 0
    fail_count = 0
    
    # A student passes if marks >= 50
    for mark in marks:
        if mark >= 50:
            pass_count += 1
        else:
            fail_count += 1
            
    # Print the final result clearly
    print(f"Marks analyzed: {marks}")
    print(f"Total students passed: {pass_count}")
    print(f"Total students failed: {fail_count}")
    print()

def task3_data_cleaner():
    """
    Task 3: Simple Data Cleaner
    Cleans and standardizes a list of user names.
    """
    print("--- Task 3: Simple Data Cleaner ---")
    names = [" Alice ", "bob", " CHARLIE "]
    
    # Remove extra spaces and convert to lowercase using list comprehension
    cleaned_names = [name.strip().lower() for name in names]
    
    print(f"Original names: {names}")
    print(f"Cleaned names: {cleaned_names}")
    print()

def task4_message_analyzer():
    """
    Task 4: Message Length Analyzer
    Analyzes message sizes and flags those longer than 10 characters.
    """
    print("--- Task 4: Message Length Analyzer ---")
    messages = ["Hi", "Welcome to the platform", "OK"]
    
    for message in messages:
        # Calculate length of the message
        msg_length = len(message)
        print(f"Message: '{message}' | Length: {msg_length}")
        
        # Flag messages longer than 10 characters
        if msg_length > 10:
            print(f"  -> FLAG: Message exceeds 10 characters.")
    print()

def task5_error_detector():
    """
    Task 5: Error Message Detector
    Detects and counts error messages from system logs.
    """
    print("--- Task 5: Error Message Detector ---")
    logs = ["INFO", "ERROR", "WARNING", "ERROR"]
    
    # Count the number of "ERROR" entries
    error_count = logs.count("ERROR")
    
    # Print the total error count
    print(f"Logs: {logs}")
    print(f"Total ERROR count: {error_count}")
    print()

if __name__ == "__main__":
    task1_login_check()
    task2_pass_fail_analyzer()
    task3_data_cleaner()
    task4_message_analyzer()
    task5_error_detector()
