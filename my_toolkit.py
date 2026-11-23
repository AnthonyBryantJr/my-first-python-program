
def calculate_average(numbers):
    """Calculate the average of a list of numbers. Return 0 if empty."""
    if len(numbers) == 0:
        return 0

    total = 0
    for number in numbers:
        total += number

    return total / len(numbers)


def find_max_and_min(numbers):
    """Find the maximum and minimum using a loop. Return (None, None) if empty."""
    if len(numbers) == 0:
        return (None, None)

    max_value = numbers[0]
    min_value = numbers[0]

    for number in numbers:
        if number > max_value:
            max_value = number
        if number < min_value:
            min_value = number

    return (max_value, min_value)


def count_occurrences(items, target):
    """Count how many times a target value appears in a list."""
    count = 0

    for item in items:
        if item == target:
            count += 1

    return count


def is_palindrome(text):
    """Check if text is a palindrome, ignoring spaces and capitalization."""
    cleaned_text = text.lower().replace(" ", "")

    return cleaned_text == cleaned_text[::-1]


def create_report(title, scores):
    """Create a formatted score report with average, highest, and lowest."""
    average = calculate_average(scores)
    highest, lowest = find_max_and_min(scores)

    report = (
        f"--- {title} ---\n"
        f"Number of Scores: {len(scores)}\n"
        f"Average Score: {average:.2f}\n"
        f"Highest Score: {highest}\n"
        f"Lowest Score: {lowest}"
    )

    return report


if __name__ == "__main__":
    # Test each function
    test_scores = [85, 92, 78, 95, 88, 70, 93]

    print(f"Average: {calculate_average(test_scores)}")
    print(f"Max/Min: {find_max_and_min(test_scores)}")
    print(f"Count of 85: {count_occurrences(test_scores, 85)}")
    print(f"'racecar' palindrome: {is_palindrome('racecar')}")
    print(f"'hello' palindrome: {is_palindrome('hello')}")
    print()
    print(create_report("Class Scores", test_scores))

    # Additional edge case tests
    print("\n--- Edge Case Tests ---")

    # Empty lists
    print(f"Empty average: {calculate_average([])}")
    print(f"Empty max/min: {find_max_and_min([])}")

    # Multiple occurrences
    repeated = [5, 2, 5, 3, 5, 1]
    print(f"Count of 5: {count_occurrences(repeated, 5)}")

    # Target not found
    print(f"Count of 10: {count_occurrences(repeated, 10)}")

    # Palindrome with spaces and mixed case
    print(f"Phrase palindrome: {is_palindrome('A man a plan a canal Panama')}")
    print(f"Mixed case palindrome: {is_palindrome('RaceCar')}")

    # Single character
    print(f"Single character palindrome: {is_palindrome('A')}")

    # Empty string
    print(f"Empty string palindrome: {is_palindrome('')}")

    # Negative numbers
    negative_numbers = [-10, -5, -20]
    print(f"Negative max/min: {find_max_and_min(negative_numbers)}")

    # Empty report
    print()
    print(create_report("Empty Class", []))
