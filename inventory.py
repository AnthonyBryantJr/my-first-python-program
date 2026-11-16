def show_inventory(inventory):
    print("\n--- Store Inventory ---")
    print(f"{'Product':<16}{'Unit Price':>12}{'Quantity':>10}{'Value':>14}")
    print("-" * 52)

    total_value = 0.0
    low_stock = set()

    for name, product in inventory.items():
        price = product["price"]
        quantity = product["quantity"]
        value = price * quantity
        total_value += value

        unit_price = f"${price:,.2f}"
        item_value = f"${value:,.2f}"
        print(f"{name:<16}{unit_price:>12}{quantity:>10}{item_value:>14}")

        # Rebuild the set from current quantities after each update.
        if quantity < 10:
            low_stock.add(name)

    print(f"\nTotal inventory value: ${total_value:,.2f}")
    if low_stock:
        print(f"Low-stock alert: {', '.join(sorted(low_stock))}")
    else:
        print("Low-stock alert: No products below 10 units.")


def main():
    inventory = {
        "laptop": {"price": 999.99, "quantity": 15},
        "mouse": {"price": 29.99, "quantity": 50},
        "keyboard": {"price": 59.99, "quantity": 8},
        "monitor": {"price": 179.99, "quantity": 12},
    }

    show_inventory(inventory)

    while True:
        choice = input("\n[L]ook up, [U]pdate quantity, or [Q]uit: ").strip().lower()
        if choice == "q":
            break
        if choice not in ("l", "u"):
            print("Choose L, U, or Q.")
            continue

        name = input("Product name: ").strip().lower()
        product = inventory.get(name)
        if product is None:
            print(f"Product not found: {name}")
            continue

        if choice == "l":
            print(f"{name}: ${product['price']:,.2f} each, {product['quantity']} in stock")
            continue

        try:
            quantity = int(input(f"New quantity for {name} (currently {product['quantity']}): "))
        except ValueError:
            print("Enter a whole number for the quantity.")
            continue

        if quantity < 0:
            print("Quantity must be zero or greater.")
            continue

        product["quantity"] = quantity
        show_inventory(inventory)


if __name__ == "__main__":
    main()
