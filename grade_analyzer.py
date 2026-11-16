def main():
    scores = [88, 45, 92, 67, 73, 95, 81, 56, 78, 100, 62, 85, 90, 38, 71]
    grades = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

    # Check the thresholds from highest to lowest so each score counts once.
    for score in scores:
        if score >= 90:
            grade = "A"
        elif score >= 80:
            grade = "B"
        elif score >= 70:
            grade = "C"
        elif score >= 60:
            grade = "D"
        else:
            grade = "F"
        grades[grade] += 1

    count = len(scores)
    failing = grades["F"]
    passing = count - failing
    average = sum(scores) / count

    print("=== Grade Analyzer ===")
    print(f"Total scores: {count}")
    print(f"Average: {average:.1f}")
    print(f"Highest: {max(scores)}")
    print(f"Lowest: {min(scores)}")
    print(f"Passing: {passing} ({passing / count:.1%})")
    print(f"Failing: {failing} ({failing / count:.1%})")

    print("\nGrade Distribution:")
    for grade, student_count in grades.items():
        print(f"{grade}: {student_count} students")

    print("\n--- Add More Scores ---")
    while True:
        entry = input("Enter a score (or 'done' to finish): ").strip()
        if entry.lower() == "done":
            break

        try:
            score = int(entry)
        except ValueError:
            print("Enter a whole-number score from 0 to 100.")
            continue

        if not 0 <= score <= 100:
            print("Score must be between 0 and 100.")
            continue

        scores.append(score)
        average = sum(scores) / len(scores)
        print(f"Updated average: {average:.1f}")

    print(f"\nFinal average: {average:.1f}")


if __name__ == "__main__":
    main()
