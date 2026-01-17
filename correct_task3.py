# Write your corrected implementation for Task 3 here.
# Do not modify `task3.py`.

def average_valid_measurements(values):
    """
    Calculate the average of valid numeric measurements, ignoring None values.
    
    Args:
        values: List of values (int, float, or None).
        
    Returns:
        float: Average of valid numeric values.
        
    Raises:
        ValueError: If no valid numeric values are found.
    """
    if values is None:
        raise ValueError("Input list cannot be None")
    
    total = 0.0
    count = 0
    
    for v in values:
      
        if v is None:
            continue
        
        
        try:
            numeric_value = float(v)
            
            if not (isinstance(v, (int, float)) and (v != v or abs(v) == float('inf'))):
                total += numeric_value
                count += 1
        except (ValueError, TypeError):
            
            continue
    
    if count == 0:
        raise ValueError("No valid numeric values found in the input list")
    
    return total / count