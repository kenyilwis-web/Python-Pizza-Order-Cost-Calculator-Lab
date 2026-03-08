def ask_size() -> str:
    while True:
        size = input("Choose pizza size (S for Small, L for Large): ").strip().upper()
        if size in {"S", "L"}:
            return size
        print("Please enter a valid size: S or L.")


def ask_non_negative_int(prompt: str) -> int:
    while True:
        response = input(prompt).strip()
        if response.isdigit():
            return int(response)
        print("Please enter a non-negative whole number.")


def calculate_delivery_fee(miles: int) -> int:
    if miles <= 5:
        return 2
    return 2 + (miles - 5)


def calculate_bill(size: str, topping_count: int, miles: int) -> int:
    base_prices = {"S": 8, "L": 12}
    base_price = base_prices[size]
    toppings_cost = topping_count
    delivery_fee = calculate_delivery_fee(miles)
    bill = base_price + toppings_cost + delivery_fee

    return bill


def main() -> None:
    print("Welcome to Python Pizza Deliveries!")

    pizza_size = ask_size()
    toppings = ask_non_negative_int("How many additional toppings would you like? ")
    distance_miles = ask_non_negative_int("How many miles is the delivery distance? ")

    total_bill = calculate_bill(pizza_size, toppings, distance_miles)
    print(f"Your final bill is: ${total_bill}.")


if __name__ == "__main__":
    main()