VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {
    "MARKET",
    "LIMIT",
    "STOP"
}


def validate_symbol(symbol: str):
    """
    Basic symbol validation.
    Example: BTCUSDT, ETHUSDT
    """

    symbol = symbol.upper()

    if not symbol:
        raise ValueError("Symbol cannot be empty.")

    if not symbol.endswith("USDT"):
        raise ValueError("Only USDT futures symbols are supported.")

    return symbol


def validate_side(side: str):
    """
    Validate BUY / SELL
    """

    side = side.upper()

    if side not in VALID_SIDES:
        raise ValueError("Side must be either BUY or SELL.")

    return side


def validate_order_type(order_type: str):
    """
    Validate MARKET / LIMIT / STOP LIMIT
    """

    order_type = order_type.upper()

    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be MARKET or LIMIT.")

    return order_type


def validate_quantity(quantity):
    """
    Quantity must be > 0
    """

    try:
        quantity = float(quantity)
    except ValueError:
        raise ValueError("Quantity must be a number.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return quantity


def validate_price(price):
    """
    Price validation for LIMIT orders.
    """

    try:
        price = float(price)
    except ValueError:
        raise ValueError("Price must be a number.")

    if price <= 0:
        raise ValueError("Price must be greater than zero.")

    return price


def validate_inputs(
    symbol,
    side,
    order_type,
    quantity,
    price=None,
    stop_price=None
):
    """
    Validate all order inputs.
    """

    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)

    if order_type == "LIMIT":
        MIN_NOTIONAL = 50
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")

        price = validate_price(price)

        if price * quantity < MIN_NOTIONAL:
            raise ValueError(
                f"Order value must be at least {MIN_NOTIONAL} USDT."
        )

    elif order_type == "STOP":

        if price is None:
            raise ValueError("Price is required for STOP orders.")

        if stop_price is None:
            raise ValueError("Stop Price is required for STOP orders.")

        price = validate_price(price)
        stop_price = validate_price(stop_price)

        if price * quantity < MIN_NOTIONAL:
            raise ValueError(
                f"Order value must be at least {MIN_NOTIONAL} USDT."
        )

    return {
        "symbol": symbol,
        "side": side,
        "order_type": order_type,
        "quantity": quantity,
        "price": price,
        "stop_price": stop_price,
    }