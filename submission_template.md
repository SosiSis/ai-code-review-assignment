# AI Code Review Assignment (Python)

## Candidate
- Name: Sosina Sisay Melese
- Approximate time spent: 72 minutes

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- **Incorrect denominator:** Divides by len(orders) instead of count non cancelled orders.

- **Division by zero risk:** No handling for empty orders list or all cancelled orders.

- **KeyError potential:** Assumes every order dict has "status" and "amount" keys without validation.

### Edge cases & risks

- An empty orders list can pose a risk of a ZeroDivisionError.

- All cancelled orders can pose a risk of a ZeroDivisionError.

- Orders missing "status" or "amount" keys can pose a risk of a KeyError .

- Non-dict items in list can pose a risk of a TypeError when accessing keys.

- Negative or zero order amounts may be invalid business logic .

- Non-numeric amount values can pose a risk of a TypeError during addition .

### Code quality / design issues
- No input validation or error handling

- No docstring or type hints

- Implicit assumption about order structure

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only non-cancelled orders for denominator

- Add input validation for empty lists, dict keys, and data types

- Validate order amounts are numeric and non-negative

- Add comprehensive error handling with descriptive exceptions

- Include docstring with clear contract and examples

- Handle edge cases gracefully

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

Critical test scenarios:

- **Empty input:** Empty list should raise clear error

- **All cancelled orders:** Should raise ZeroDivisionError with meaningful message

- **Mixed statuses:** Verify only non-cancelled orders are counted

- **Data validation:** Test with missing keys, wrong types, negative amounts

- **Normal cases:** Various combinations of order values and statuses

- **Edge values:** Zero amounts, very large amounts

**Why these tests matter:** Business logic correctness is crucial for financial calculations. Incorrect averages could lead to wrong business decisions. Input validation ensures system robustness against malformed data.


## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- **Inaccurate:** Says it divides by "number of orders" instead of "number of non cancelled orders"

- **Misleading:** Claims it "correctly excludes" cancelled orders, but uses wrong denominator

- **Incomplete:** Doesn't mention input assumptions or error conditions

- **Overconfident:** States it works "correctly" when it has a critical bug

### Rewritten explanation

- This function calculates the average value of orders with "completed" or similar non cancelled statuses. It sums the amounts of orders where status != "cancelled" and divides by the count of those valid orders, not the total orders count. The function assumes each order is a dictionary with "amount" (numeric) and "status" (string) keys. It does not handle edge cases like empty lists, missing keys, or all-cancelled orders, which will cause runtime exceptions.

## 4) Final Judgment
- Decision: Request Changes 
- Justification: Contains a critical mathematical bug (wrong denominator) that produces incorrect averages. Missing essential input validation makes it unsafe for production use. The function will crash or produce wrong results with common edge cases.
- Confidence & unknowns: High confidence in identified issues. Business requirements regarding refunded orders, pending orders, and other statuses besides "canceled" are unknown.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- **Insufficient validation:** Only checks for "@" presence, accepting many invalid formats

- **No input validation:** Doesn't handle None input or non-iterable inputs

### Edge cases & risks
- Strings with multiple "@" (e.g., "user@@domain.com") incorrectly accepted

- "@" at start or end (e.g., "@domain.com", "user@") incorrectly accepted

- No domain or Top-level domain validation (e.g., "user@com" accepted)

- Whitespace not trimmed (e.g., " user@domain.com " counted as valid but may fail downstream)

- Non-string items in list cause no error but may not be intended behavior

- Empty strings counted as invalid, which is correct but not documented

### Code quality / design issues
- Overly simplistic validation logic.

- No docstring or specification of what constitutes a "valid email".

- Silent failure on non-string inputs it could be feature or bug depending on requirements.

- No consideration of international email formats or special characters.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Implemented regex validation: Uses pattern  `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$` for comprehensive format checking

- Add input validation for None and non-iterable inputs.

- Trim whitespace from email strings.

- Skip empty strings and non-string values.

- Add docstring clarifying validation criteria.

- Regex provides better validation than structural checks while remaining readable

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

Critical test scenarios:

**Basic valid emails:** Standard formats with common Top-level domains

**Basic invalid emails:** Invalid patterns: Missing "@", multiple "@", "@" at edges, no Top-level domain.

**Edge cases:** Empty strings, whitespace-only, None values in list

**Format variations:** Subdomains, plus addressing, special characters

**Regex-specific cases:** Special characters in local part, hyphenated domains, case variations

**International considerations:** Long Top-level domains (.museum, .travel), though limited by regex pattern

**Performance:** Large lists of emails to ensure regex compilation doesn't cause issues

**Why these tests matter:**  A good balance is key to email validation. If you validate an email too strictly, legitimate users will be rejected and get frustrated. On the other hand, if your validation is too loose, you will allow spam in and/or bad data. Using a regex as a means to find the middle ground, we can reject the majority of incorrect formats while still accepting many valid formats.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- Misleading definition: Claims to identify "valid email addresses" but uses trivial "@" check

- Overstatement: "Safely ignores invalid entries" - actually accepts many invalid entries

- Incomplete: Doesn't specify what constitutes a valid email

- Untested claim: "Handles empty input correctly" ,which is true but trivial

### Rewritten explanation
- This function counts strings that contain the "@" character, using this as a minimal filter for email-like strings. It does not perform comprehensive email validatio strings like "@", "a@", "@b", or "a@b" would all be counted. The function returns 0 for empty lists and skips non-string items silently. For actual email validation, more thorough checks (domain format, Top-level domain, etc.) would be necessary.

## 4) Final Judgment
- Decision: Request Changes
- Justification: Validation logic is dangerously simplistic for any production use. Would accept clearly invalid email formats, compromising data quality. Function needs clearer specification of what constitutes a "valid email" and corresponding implementation.
- Confidence & unknowns: High confidence in validation insufficiency. Specific business requirements for email validation strictness, internationalization needs, and whether the function should raise errors on non-string inputs are unknown.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- **Incorrect denominator:** Uses len(values) instead of count of non None values

- **Potential runtime errors:** float(v) can raise ValueError for non-convertible strings

- **Division by zero:** No handling for all None lists or empty lists

### Edge cases & risks
- All None values can pose a risk of ZeroDivisionError.

- Mixed convertible/non-convertible values can pose a risk of ValueError from float().

- NaN or infinite float values can pose a risk of mathematically invalid averages.

- Empty list can pose a risk of ZeroDivisionError.

- Non-iterable input can pose a risk of TypeError.

- Boolean values convert to 1.0 or 0.0 which may not be intended

### Code quality / design issues
- No input validation or error handling

- Implicit type conversion may hide data quality issues

- No handling of special float values (NaN, inf)

- No docstring explaining what constitutes "valid"

- Silent failure mode for non-convertible values could mask data issues

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only successfully converted values for denominator

- Add try-except for float conversion to handle non-numeric values gracefully

- Validate input is not None and is iterable

- Add option to skip or handle NaN/inf values

- Raise clear exceptions for edge cases (no valid values, empty input)

- Add docstring clarifying behavior and edge cases

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

Critical test scenarios:

**Mixed validity:** None values, numeric strings, non-numeric strings, integers, floats

**Edge numeric values:** Zero, negative numbers, very large/small numbers

**Special float values:** NaN, infinity (should these be included or excluded?)

**Empty and all None lists:** Should raise clear errors

**Type variations:** Booleans, numeric types, non-convertible types

**Precision testing:** Large datasets, floating-point accumulation errors

**Error conditions:** None input, non-iterable input, memory errors with huge lists

**Why these tests matter:** Scientific and data processing functions must handle messy real world data gracefully. Incorrect averaging can lead to wrong insights. The function's behavior with edge cases should be well-defined and documented.


## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- Mathematically incorrect: Claims to ignore None values but uses them in denominator

- False safety claim: "Safely handles mixed input types" actually crashes on non-convertible strings

- Overconfident: "Ensures an accurate average" produces wrong average due to denominator bug

- Incomplete: Doesn't mention error conditions or limitations

### Rewritten explanation
- This function attempts to calculate the average of numeric values in a list while skipping None entries. However, it has a critical bug: it divides the sum of non None values by the total number of elements (including Nones), producing incorrect results. Additionally, it will crash if any non None value cannot be converted to float (e.g., strings like "abc"). The function does not handle empty lists or all None lists, resulting in division by zero errors. 

## 4) Final Judgment
- Decision: Request Changes
- Justification: Contains a critical mathematical bug producing wrong averages. Lacks error handling for common edge cases. The `float()` conversion will fail on non-numeric strings, making the function unreliable for real world data.
- Confidence & unknowns: High confidence in identified issues.It is unknown whether boolean values should be converted to numbers, how to handle NaN/inf values, and whether non-convertible values should be skipped or cause errors.
