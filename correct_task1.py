# Write your corrected implementation for Task 1 here.
# Do not modify `task1.py`.

def calculate_average_order_value(orders):
    """
    Calculate the average order value for non-cancelled orders.
    
    Args:
        orders: List of dictionaries with "amount" (float/int) and "status" (str) keys.
        
    Returns:
        float: Average value of non-cancelled orders.
        
    Raises:
        ZeroDivisionError: If there are no non-cancelled orders.
        ValueError: If orders is empty or invalid.
    """
    if not orders:
        raise ValueError("orders list cannot be empty")
    
    total = 0
    valid_order_count = 0
    
    for order in orders:
        if not isinstance(order, dict):
            raise ValueError(f"Expected dict, got {type(order).__name__}")
        
        if "status" not in order or "amount" not in order:
            raise ValueError("Each order must contain 'status' and 'amount' keys")
        
        if order["status"] != "cancelled":
            if not isinstance(order["amount"], (int, float)):
                raise ValueError(f"Amount must be numeric, got {type(order['amount']).__name__}")
            if order["amount"] < 0:
                raise ValueError("Order amount cannot be negative")
            
            total += order["amount"]
            valid_order_count += 1
    
    if valid_order_count == 0:
        raise ZeroDivisionError("No non-cancelled orders to calculate average")
    
    return total / valid_order_count