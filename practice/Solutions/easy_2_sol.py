def calculate_average(grades):
    """Calculate the average of a list of grades"""
    total = sum(grades)
    average = total / len(grades)
    return average


def get_letter_grade(score):
    """Convert a numeric score to a letter grade"""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def pass_or_fail(score):
    """Determine if a student passed (60 or above)"""
    if score >= 60:  # BUG: Should be >= 60
        return "Pass"
    else:
        return "Fail"


def test():
    # Test 1: Calculate average
    grades = [85, 92, 78, 90, 88]
    avg = calculate_average(grades)
    print(f"Grades: {grades}")
    print(f"Average: {avg:.1f}")
    print(f"Expected: 86.6\n")
    
    # Test 2: Letter grade
    test_scores = [95, 85, 75, 65, 55]
    print("Letter Grades:")
    for score in test_scores:
        print(f"  {score} -> {get_letter_grade(score)}")
    
    # Test 3: Pass or Fail (Edge case test)
    print(f"\nScore 60: {pass_or_fail(60)}")
    print(f"Expected: Pass")
    print(f"Score 59: {pass_or_fail(59)}")
    print(f"Expected: Fail")

test()