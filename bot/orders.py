from bot.client import BinanceClient
from bot.validators import validate_inputs

client = BinanceClient()


def place_order(
    symbol,
    side,
    order_type,
    quantity,
    price=None,
    stop_price=None
):
    """
    Validates input and routes
    the request to the correct order method.
    """

    validated = validate_inputs(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
        stop_price=stop_price
    )

    symbol = validated["symbol"]
    side = validated["side"]
    order_type = validated["order_type"]
    quantity = validated["quantity"]
    price = validated["price"]
    stop_price = validated["stop_price"]

    if order_type == "MARKET":
        response = client.place_market_order(
            symbol=symbol,
            side=side,
            quantity=quantity
        )

    elif order_type == "LIMIT":
        response = client.place_limit_order(
            symbol=symbol,
            side=side,
            quantity=quantity,
            price=price
        )

    elif order_type == "STOP":
        response = client.place_stop_limit_order(
            symbol=symbol,
            side=side,
            quantity=quantity,
            price=price,
            stop_price=stop_price
        )

    else:
        raise ValueError("Unsupported order type.")
    
    success = (
        response.get("code") is None
        and "orderId" in response
    )

    return {
        "success": success,
        "response": response
    }