#!/usr/bin/env python3
# Alternative Pizza Pricing Program – 4-for-3 Offer
# Author: Mithlesh Yadav

import sys

def get_prices_from_user():
    prices = []
    while len(prices) < 4:
        try:
            price = float(input(f"Enter price for pizza {len(prices)+1}: "))
            if price <= 0:
                print("Price must be greater than 0.")
                continue
            prices.append(price)
        except ValueError:
            print("Invalid input. Enter a number.")
    return prices

def get_prices_from_file(file_path):
    try:
        with open(file_path, "r") as f:
            prices = [float(line.strip()) for line in f if float(line.strip()) > 0]
        if len(prices) != 4:
            print("File must contain exactly 4 valid prices.")
            return None
        return prices
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

def calculate_total(prices):
    cheapest = min(prices)
    total = sum(prices) - cheapest
    discount = (cheapest / sum(prices)) * 100
    return total, discount

def main():
    print("Beckett Pizza Plaza – 4-for-3 Offer")
    print("----------------------------------")

    if len(sys.argv) > 1:
        prices = get_prices_from_file(sys.argv[1])
        if not prices:
            return
    else:
        prices = get_prices_from_user()

    total, discount = calculate_total(prices)
    print(f"Order Total is £{total:.2f}")
    print(f"Discount received: {discount:.0f}%")

if __name__ == "__main__":
    main()
