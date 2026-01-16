#!/usr/bin/env python3
# Password Security Check Program – Task 2
# Author: Mithlesh Yadav

import random

def get_random_positions(length, count=3):
    """Return a list of 'count' unique random positions in the password (1-based)."""
    return random.sample(range(1, length + 1), count)

def check_characters(password, positions):
    """Ask user for characters at given positions and check them."""
    for pos in positions:
        user_char = input(f"Enter the character at position {pos}: ")
        if user_char != password[pos - 1]:
            return False
    return True

def main():
    password = input("Enter your password: ")

    if len(password) < 9:
        print("Password too short. Minimum length is 9 characters.")
        return

    positions = get_random_positions(len(password))
    print("Security Check: Please enter characters at the following positions.")

    if check_characters(password, positions):
        print("Security check passed ✅")
    else:
        print("Security check failed ❌")

if __name__ == "__main__":
    main()
