import argparse

from bot.orders import place_order
from bot.validators import validate_symbol, validate_quantity, validate_price
from bot.logging_config import logger
import sys

def print_summary(result):

    if not result["success"]:

        response = result["response"]

        print("\n" + "=" * 50)
        print(" !!ORDER FAILED!!")
        print("=" * 50)
        print(f"Error Code : {response.get('code')}")
        print(f"Message    : {response.get('msg')}")
        print("=" * 50)

        return

    response = result["response"]

    print("\n" + "=" * 50)
    print("[ORDER PLACED SUCCESSFULLY]")
    print("=" * 50)

    print(f"Order ID       : {response.get('orderId')}")
    print(f"Symbol         : {response.get('symbol')}")
    print(f"Side           : {response.get('side')}")
    print(f"Type           : {response.get('type')}")
    print(f"Status         : {response.get('status')}")
    print(f"Original Qty   : {response.get('origQty')}")
    print(f"Executed Qty   : {response.get('executedQty')}")
    print(f"Average Price  : {response.get('avgPrice')}")
    print("=" * 50)

def banner():

    print("\n" + "=" * 50)
    print("      BINANCE FUTURES TRADING BOT")
    print("=" * 50)


def get_symbol():

    while True:

        symbol = input("Symbol (BTCUSDT): ").upper()

        try:
            validate_symbol(symbol)
            return symbol

        except ValueError as e:
            print(f" !!{e}!!")


def get_side():

    while True:

        print("\nSelect Side")
        print("1. BUY")
        print("2. SELL")

        choice = input("Choice: ")

        if choice == "1":
            return "BUY"

        if choice == "2":
            return "SELL"

        print("Invalid choice.")


def get_quantity():

    while True:

        quantity = input("Quantity: ")

        try:
            return validate_quantity(quantity)

        except ValueError as e:
            print(e)


def get_price():

    while True:

        price = input("Price: ")

        try:
            return validate_price(price)

        except ValueError as e:
            print(e)


def confirm(order):

    print("\nReview Order")
    print("-" * 40)

    for k, v in order.items():

        if v is not None:
            print(f"{k:<12}: {v}")

    print("-" * 40)

    while True:

        c = input("Confirm? (Y/N): ").upper()

        if c == "Y":
            return True

        if c == "N":
            return False


def interactive_mode():

    while True:

        print("\nChoose Order Type")

        print("1. MARKET")
        print("2. LIMIT")
        print("3. STOP")
        print("4. EXIT")

        option = input("Choice: ")

        if option == "4":
            break

        symbol = get_symbol()
        side = get_side()
        quantity = get_quantity()

        price = None
        stop_price = None

        if option == "1":

            order_type = "MARKET"

        elif option == "2":

            order_type = "LIMIT"
            price = get_price()

        elif option == "3":

            order_type = "STOP"
            price = get_price()
            stop_price = get_price()

        else:

            print("Invalid option.")
            continue

        order = {
            "symbol": symbol,
            "side": side,
            "order_type": order_type,
            "quantity": quantity,
            "price": price,
            "stop_price": stop_price
        }

        if not confirm(order):

            print("Order cancelled.")
            continue

        result = place_order(**order)

        print_summary(result)

def cli_mode():

    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True,
                        choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True,
                        choices=["MARKET", "LIMIT", "STOP"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop-price", dest="stop_price", type=float)

    args = parser.parse_args()

    result = place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price,
        stop_price=args.stop_price
    )

    print_summary(result)

def main():

    try:

        if len(sys.argv) > 1:
            print("2. Command Line Mode")
            cli_mode()
        else:
            banner()
            print("1. Interactive Mode")
            interactive_mode()

    except KeyboardInterrupt:

        print("\nProgram terminated by user.")

    except ValueError as e:

        print(f"\nValidation Error: {e}")

    except Exception as e:

        logger.exception("=" * 50)
        logger.exception("UNEXPECTED ERROR")
        logger.exception(str(e))
        logger.exception("=" * 50)

        return {
            "code": -2,
            "msg": str(e)
        }


if __name__ == "__main__":
    main()