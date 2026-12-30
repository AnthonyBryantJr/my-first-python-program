"""Student grade tracker. Replace only the five stubs in your starter if provided."""
import csv
from pathlib import Path


def load_students(filepath):
    """Read CSV rows into a list of dictionaries; handle a missing file."""
    try:
        with open(filepath, newline='', encoding='utf-8') as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        print(f"Error: Student data file not found: {filepath}")
        return []


def calculate_average(grades):
    """Average valid numeric grades, skipping blanks; return None if empty."""
    valid = []
    for grade in grades:
        if grade is None or str(grade).strip() == '':
            continue
        try:
            valid.append(float(grade))
        except (ValueError, TypeError):
            continue
    return round(sum(valid) / len(valid), 1) if valid else None


def get_letter_grade(average):
    """Convert an average to its letter grade."""
    if average is None:
        return 'N/A'
    if average >= 90:
        return 'A'
    if average >= 80:
        return 'B'
    if average >= 70:
        return 'C'
    if average >= 60:
        return 'D'
    return 'F'


def generate_report(students):
    """Calculate individual and class statistics."""
    results = []
    distribution = {letter: 0 for letter in ('A', 'B', 'C', 'D', 'F')}
    for student in students:
        grades = [student.get(subject, '') for subject in ('math', 'science', 'english', 'history')]
        average = calculate_average(grades)
        letter = get_letter_grade(average)
        results.append({'name': student.get('student_name', ''), 'average': average, 'grade': letter})
        if letter in distribution:
            distribution[letter] += 1
    averages = [entry['average'] for entry in results if entry['average'] is not None]
    return {
        'total_students': len(students),
        'class_average': round(sum(averages) / len(averages), 1) if averages else None,
        'highest_average': max(averages) if averages else None,
        'lowest_average': min(averages) if averages else None,
        'grade_distribution': distribution,
        'students': results,
    }


def write_report(report, filepath):
    """Write a readable class summary and all individual results."""
    def fmt(value):
        return f'{value:.1f}' if value is not None else 'N/A'

    with open(filepath, 'w', encoding='utf-8') as file:
        file.write('STUDENT GRADE REPORT\n====================\n')
        file.write(f"Total students: {report['total_students']}\n")
        file.write(f"Class average: {fmt(report['class_average'])}\n")
        file.write(f"Highest average: {fmt(report['highest_average'])}\n")
        file.write(f"Lowest average: {fmt(report['lowest_average'])}\n\n")
        file.write('Grade Distribution:\n')
        for letter, count in report['grade_distribution'].items():
            file.write(f'  {letter}: {count}\n')
        file.write('\nIndividual Student Results:\n')
        for student in report['students']:
            file.write(f"  {student['name']}: {fmt(student['average'])} ({student['grade']})\n")


def main():
    """Standalone runner. Keep the original main() unchanged in your starter."""
    print('Loading student data...')
    students = load_students(Path(__file__).parent / 'data' / 'students.csv')
    print(f'Loaded {len(students)} students.')
    print('Generating report...')
    report = generate_report(students)
    print('\n--- Summary ---')
    print(f"Total students: {report['total_students']}")
    for label, key in [('Class average', 'class_average'), ('Highest average', 'highest_average'), ('Lowest average', 'lowest_average')]:
        value = report[key]
        print(f'{label}: {value:.1f}' if value is not None else f'{label}: N/A')
    print('\nGrade Distribution:')
    for letter, count in report['grade_distribution'].items():
        print(f'  {letter}: {count}')
    print('\nTop 5 students:')
    ranked = sorted((s for s in report['students'] if s['average'] is not None), key=lambda s: s['average'], reverse=True)
    for student in ranked[:5]:
        print(f"  {student['name']} {student['average']:.1f} ({student['grade']})")
    output = Path(__file__).parent / 'grade_report.txt'
    write_report(report, output)
    print('\nReport written to grade_report.txt')


if __name__ == '__main__':
    main()
