# Notes

## Assumptions Made

### Task 1 — Average Order Value
1. **Business logic assumptions**:
   - Only "cancelled" orders should be excluded (not "refunded", "pending", etc.)
   - Order amounts should be non-negative (no refunds represented as negative amounts)
   - All orders must have both "status" and "amount" keys

2. **Performance assumptions**:
   - The orders list is small to medium-sized (not millions of orders)
   - Floating-point precision is acceptable for financial calculations
   - No requirement for exact decimal arithmetic (Decimal type)

### Task 2 — Count Valid Emails
1. **Validation scope**:
   - Basic format validation is sufficient (not RFC 5322 compliant).
   - International email domains with non-ASCII characters are not required.
   - Domain existence verification is not needed.
   - Email case sensitivity is not addressed (treats USER@DOMAIN.COM as valid).

2. **Regex pattern choice**:
   - Chose simplified pattern: `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`
   - This is a common, readable pattern that catches most invalid formats
   - Rejects emails with:
     - No @ symbol or multiple @ symbols
     - Missing domain or Top-level domain
     - Top-level domain with only 1 character
     - Invalid characters in local part

### Task 3 — Aggregate Valid Measurements
1. **Data quality handling**:
   - NaN and infinite values should be skipped (not included in average)
   - Non-convertible values should be silently ignored
   - Empty input should raise an error (not return 0 or NaN)

2. **Type conversion**:
   - Boolean values (True/False) convert to 1.0/0.0 when passed to float()
   - This may or may not be desired behavior depending on use case
   - Decision: Accept this conversion as it's standard Python behavior

## Known Limitations

### Task 1 Limitations
1. **Floating-point precision**: For exact financial calculations, `decimal.Decimal` would be better
2. **Status handling**: Only handles "cancelled" status explicitly
3. **Performance**: O(n) time complexity, but no optimization for very large datasets
4. **Memory**: Creates no copies, but could be problematic with extremely large order lists

### Task 2 Limitations
1. **Regex limitations**:
   - Doesn't handle quoted local parts (`"user name"@domain.com`)
   - Doesn't allow IP addresses in domain (`user@[192.168.1.1]`)
   - Top-level domain validation is simplistic (assumes alphabetical only)
2. **Internationalization**: Doesn't support internationalized domain names (IDN)
3. **Length validation**: Doesn't check email length limits (RFC 5321: 64 chars local, 255 total)

### Task 3 Limitations
1. **Error masking**: Silently skipping invalid values might hide data quality issues
2. **Performance**: try/except block inside loop has overhead
3. **Memory**: Could use generator for large datasets instead of list
4. **Statistical robustness**: No handling of outliers beyond NaN/inf

## Alternative Approaches Considered

### Task 1 Alternatives
1. **Using `decimal.Decimal`**:
   - Pros: Exact arithmetic, better for financial calculations
   - Cons: Slower, more memory, different API
   - Decision: Stuck with float for simplicity unless requirements specify otherwise

2. **Generator expression**:
   ```python
   valid_amounts = (o["amount"] for o in orders if o.get("status") != "cancelled")
   # Would need to handle empty case separately
   ```
   - Pros: More Pythonic, potentially more efficient
   - Cons: Harder to add validation and error handling
   - Decision: Used explicit loop for clarity and better error messages

### Task 2 Alternatives
1. **Full RFC 5322 validation**:
   - Using `email-validator` library or complex regex
   - Pros: Truly comprehensive validation
   - Cons: Overkill for most applications, slower, external dependency
   - Decision: Simplified regex is sufficient for stated requirements

2. **Two-pass approach**:
   - First filter obvious invalid (no @), then apply regex
   - Pros: Could be faster for lists with many invalid entries
   - Cons: More complex code
   - Decision: Single regex pass is cleaner and performance difference negligible

3. **Using built-in `email.utils.parseaddr`**:
   ```python
   from email.utils import parseaddr
   # parseaddr returns (name, address) tuple
   ```
   - Pros: Standard library, handles quoted names
   - Cons: Very permissive (accepts many invalid formats)
   - Decision: Regex provides better control over validation strictness

### Task 3 Alternatives
1. **Using `statistics.mean` with filter**:
   ```python
   import statistics
   valid = [float(v) for v in values if v is not None]
   return statistics.mean(valid)
   ```
   - Pros: Uses standard library, handles edge cases
   - Cons: Less control, converts all values at once (memory)
   - Decision: Custom loop allows better error handling and NaN filtering

2. **Context manager for error handling**:
   - Wrap float conversion in a custom context manager
   - Pros: Cleaner separation of concerns
   - Cons: Over-engineering for simple function
   - Decision: Simple try/except is appropriate

3. **Different NaN/inf handling**:
   - Option A: Include them (average becomes NaN/inf)
   - Option B: Skip them (current approach)
   - Option C: Raise error
   - Decision: Skipping is most practical for data cleaning scenarios

## Design Trade-offs

1. **Error handling vs. simplicity**:
   - Chose explicit error raising over silent failures
   - Makes bugs easier to detect but requires callers to handle exceptions

2. **Validation strictness**:
   - Balanced between too strict (rejects valid data) and too permissive (accepts invalid)
   - Task 2 regex represents a reasonable middle ground

3. **Performance vs. clarity**:
   - Prioritized clear, maintainable code over micro-optimizations
   - All solutions are O(n) with reasonable constant factors

4. **Completeness vs. scope**:
   - Addressed all critical bugs from assignment
   - Left some edge cases (like international emails) as known limitations
   - Documented assumptions so reviewers understand scope boundaries

## If Requirements Were Different

If this were production code, I would:
1. **Add type hints** for better IDE support and documentation
2. **Include unit tests** for all edge cases mentioned
3. **Consider performance optimizations** for large datasets
4. **Add configuration options** (e.g., strict vs. lenient validation)
5. **Implement logging** for debugging invalid inputs
6. **Create a more comprehensive error hierarchy**