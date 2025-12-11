"""
Real-time Currency Converter (API Version)
Author: Isomiddin

Description:
    - Uses a free public API (exchangerate.host) to fetch live exchange rates.
    - Converts amounts between any two currencies (e.g., USD -> EUR).
    - CLI menu with input validation and clear error messages.

Requirements:
    pip install requests
"""

from __future__ import annotations

import sys
from typing import Optional

import requests


API_URL = "https://api.exchangerate.host/convert"


def fetch_rate(from_currency: str, to_currency: str) -> Optional[float]:
    params = {
        "from": from_currency.upper(),
        "to": to_currency.upper(),
        "amount": 1,
    }

    try:
        response = requests.get(API_URL, params=params, timeout=10)
    except requests.RequestException as exc:
        print(f"Network error: {exc}")
        return None

    if response.status_code != 200:
        print(f"API error: HTTP {response.status_code}")
        return None

    data = response.json()
    if not data.get("success", False):
        print("API returned an error:", data)
        return None

    result = data.get("result")
    if result is None:
        print("Could not get rate from API response.")
        return None

    return float(result)


def convert_amount(amount: float, from_currency: str, to_currency: str) -> Optional[float]:
    """
    Convert 'amount' from 'from_currency' to 'to_currency' using live rates.
    """
    rate = fetch_rate(from_currency, to_currency)
    if rate is None:
        return None
    return amount * rate 


def read_currency(prompt: str) -> str:
    """
    Read currency code from user (e.g. USD, EUR, UZS).
    """
    while True:
        code = input(prompt).strip().upper()
        if len(code) == 3 and code.isalpha():
            return code
        print("Currency code must be 3 letters (e.g. USD, EUR, UZS). Try again.")


def read_amount(prompt: str) -> float:
    """
    Read a positive float amount from user.
    """
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if value < 0:
                print("Amount must be non-negative.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")


def print_menu() -> None:
    print("\n=========== REAL-TIME CURRENCY CONVERTER ===========")
    print("1) Convert currency")
    print("2) Quick single conversion (no menu)")
    print("3) Exit")
    print("====================================================")


def menu_convert_interactive() -> None:
    """
    Interactive conversion via menu (option 1).
    """
    from_cur = read_currency("From currency (e.g. USD): ")
    to_cur = read_currency("To currency (e.g. EUR): ")
    amount = read_amount(f"Amount in {from_cur}: ")

    print("\nFetching live rate...")
    result = convert_amount(amount, from_cur, to_cur)

    if result is None:
        print("Conversion failed due to API or network error.")
        return

    print(f"\n{amount:.2f} {from_cur} ≈ {result:.2f} {to_cur}")


def quick_convert_cli(args: list[str]) -> None:
    """
    Quick mode: run like:
        python realtime_currency_converter.py USD EUR 100
    """
    if len(args) != 4:
        print("Usage: python realtime_currency_converter.py FROM TO AMOUNT")
        print("Example: python realtime_currency_converter.py USD EUR 100")
        return

    from_cur = args[1].upper()
    to_cur = args[2].upper()
    try:
        amount = float(args[3])
    except ValueError:
        print("Amount must be a number.")
        return

    print(f"Converting {amount} {from_cur} → {to_cur} (live rate)...")
    result = convert_amount(amount, from_cur, to_cur)

    if result is None:
        print("Conversion failed due to API or network error.")
        return

    print(f"{amount:.2f} {from_cur} ≈ {result:.2f} {to_cur}")


def main() -> None:
    if len(sys.argv) > 1:
        quick_convert_cli(sys.argv)
        return

    print("Welcome to Real-time Currency Converter by Isomiddin!")
    print("Note: Uses exchangerate.host (free API, no API key required).")

    while True:
        print_menu()
        choice = input("Choose (1–3): ").strip()

        if choice == "1":
            menu_convert_interactive()
        elif choice == "2":
            from_cur = read_currency("From currency: ")
            to_cur = read_currency("To currency: ")
            amount = read_amount(f"Amount in {from_cur}: ")

            print("Fetching live rate...")
            result = convert_amount(amount, from_cur, to_cur)
            if result is None:
                print("Conversion failed due to API or network error.")
            else:
                print(f"{amount:.2f} {from_cur} ≈ {result:.2f} {to_cur}")
        elif choice == "3":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
