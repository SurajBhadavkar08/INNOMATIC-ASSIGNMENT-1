# Logic Building Tasks - Data Science Internship (February 2026)

This repository contains the solutions for the **Logic Building Task – 1** assignment.

## Overview
The assigned tasks evaluate foundational Python programming concepts, including variable operations, conditional logic, looping constructs, string manipulation, and list operations. All task solutions are bundled in a clean, modular structure within the `logic_building_tasks.py` script.

---

## Code Explanation

Here is a breakdown of how each problem statement was solved:

### Task 1: User Login Check
- **Objective:** Verify if a given username and password match expected credentials (`admin` / `1234`).
- **Logic Used:** The `task1_login_check()` function utilizes an `if-else` statement to evaluate the equality of the provided variable strings against the target strings. The `and` logical operator ensures both conditions must be true for a successful login attempt.

### Task 2: Pass / Fail Analyzer
- **Objective:** Given a list of student marks, count how many students passed (marks $\geq$ 50) versus how many failed.
- **Logic Used:** The `task2_pass_fail_analyzer()` function defines two counter variables initialized at zero. A `for` loop iterates through the list of marks. During each iteration, an `if-else` condition checks if the current mark is greater than or equal to 50, incrementing the respective counter accordingly.

### Task 3: Simple Data Cleaner
- **Objective:** Standardize a messy list of names by removing extra spaces and forcing all characters to lowercase.
- **Logic Used:** The `task3_data_cleaner()` function uses a **list comprehension** to efficiently process the list. For every string in the list, the built-in `.strip()` method is called to remove leading and trailing whitespaces, and `.lower()` is called to standardize capitalization.

### Task 4: Message Length Analyzer
- **Objective:** Go through a list of messages, calculate their string length, and flag any exceeding 10 characters.
- **Logic Used:** The `task4_message_analyzer()` function loops through the message list. Inside the loop, the built-in `len()` function evaluates the size of each string. An `if` condition evaluates the calculated length and triggers a printed flag if the length is greater than 10.

### Task 5: Error Message Detector
- **Objective:** Scan a mock system log list and count occurrences of "ERROR" entries.
- **Logic Used:** The `task5_error_detector()` function effectively leverages the native Python list method `.count("ERROR")`. This eliminates the need for manual looping, making it the most Pythonic and efficient way to tally specific string occurrences in a list.

---

## How to Run the Script

Ensure you have Python installed on your system. Run the following command in your terminal:

```bash
python logic_building_tasks.py
```

## Checklist Completed
- [x] Write clean and well-structured code.
- [x] Use comments wherever necessary.
- [x] Print final results clearly.
- [ ] Submit assignment on LMS portal.
- [ ] Share GitHub link in the Discord group.
