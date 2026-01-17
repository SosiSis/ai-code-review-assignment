# Write your corrected implementation for Task 2 here.
# Do not modify `task2.py`.

import re

def count_valid_emails(emails):
    """
    Count the number of valid email addresses in a list.
    
    Uses a simplified regex pattern for basic email validation.
    
    Args:
        emails: List of strings to check as email addresses.
        
    Returns:
        int: Number of valid email addresses according to basic format rules.
        
   
    """
    if emails is None:
        return 0
    
    
 
    email_pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    
    count = 0
    for email in emails:
        
        if not isinstance(email, str):
            continue
        
       
        email = email.strip()
        if not email:
            continue
        
       
        if email_pattern.match(email):
            count += 1
    
    return count