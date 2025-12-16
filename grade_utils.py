import functools

def validate_mark_decorator(func):
    """
    Decorator to filter out marks that are non-numeric or outside the 0-100 range.
    It catches inconsistent entries before they skew calculations.
    """
    @functools.wraps(func)
    def wrapper(self, raw_grades):
        valid_grades = [] 
        
        for mark_str in raw_grades:
            try:
                # 1. Attempt to convert the string to a floating point number
                mark = float(mark_str)
                
                # 2. Check for the valid range
                if 0 <= mark <= 100:
                    valid_grades.append(mark)
                else:
                    # Inconsistent entry (e.g., 105)
                    print(f"Validation Warning: Mark out of range (0-100) filtered: {mark_str}")
            except ValueError:
                # Missing or inconsistent entry (e.g., "abc")
                print(f"Validation Warning: Non-numeric mark filtered: {mark_str}")
        
        # Pass the clean, numeric list to the original method
        return func(self, valid_grades)
    return wrapper