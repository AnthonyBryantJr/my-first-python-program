numbers = []

for position in range(1, 4):
    try:
        number = int(input(f"Enter number {position}: "))
    except ValueError:
        print("That's not a valid number. Using 0 instead.")
        number = 0
    numbers.append(number)

total = sum(numbers)
average = total / len(numbers)

print(f"\nYour numbers: {numbers[0]}, {numbers[1]}, {numbers[2]}")
print(f"Sum: {total}")
print(f"Average: {average:.2f}")
