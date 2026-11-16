print("=== Road Trip Budget Planner ===")

destination = input("Destination: ")
distance = float(input("Total distance in miles: "))
mpg = float(input("Fuel efficiency in miles per gallon: "))
while mpg <= 0:
    mpg = float(input("Enter a fuel efficiency greater than zero: "))
gas_price = float(input("Gas price per gallon: $"))
nights = int(input("Number of nights: "))
hotel_cost = float(input("Average hotel cost per night: $"))
food_budget = float(input("Daily food budget: $"))

gallons = distance / mpg
total_gas_cost = gallons * gas_price
total_hotel_cost = nights * hotel_cost
days = nights + 1
total_food_cost = days * food_budget
grand_total = total_gas_cost + total_hotel_cost + total_food_cost

gas_label = f"Gas ({gallons:.2f} gal @ ${gas_price:.2f}/gal):"
hotel_label = f"Hotel ({nights} nights @ ${hotel_cost:.2f}):"
food_label = f"Food ({days} days @ ${food_budget:.2f}):"

print(f"\nDestination: {destination}")
print(f"Distance: {distance:.2f} miles")
print("\n--- Cost Breakdown ---")
print(f"{gas_label:<34}{f'${total_gas_cost:.2f}':>10}")
print(f"{hotel_label:<34}{f'${total_hotel_cost:.2f}':>10}")
print(f"{food_label:<34}{f'${total_food_cost:.2f}':>10}")
print("-" * 44)
print(f"{'Estimated Total:':<34}{f'${grand_total:.2f}':>10}")
