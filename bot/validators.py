def validate_inputs(symbol, side, order_type, quantity, price):
    valid_sides = ["BUY", "SELL"]
    valid_types = ["MARKET", "LIMIT"]

    if side.upper() not in valid_sides:
        raise ValueError(f"Invalid side: {side}. Must be BUY or SELL.")

    if order_type.upper() not in valid_types:
        raise ValueError(f"Invalid order type: {order_type}. Must be MARKET or LIMIT.")

    try:
        quantity_value = float(quantity)
    except (TypeError, ValueError):
        raise ValueError("Quantity must be a numeric value greater than 0.")

    if quantity_value <= 0:
        raise ValueError("Quantity must be greater than 0.")

    if order_type.upper() == "LIMIT":
        if price is None:
            raise ValueError("LIMIT orders require a valid price greater than 0.")
        try:
            price_value = float(price)
        except (TypeError, ValueError):
            raise ValueError("LIMIT orders require a numeric price greater than 0.")

        if price_value <= 0:
            raise ValueError("LIMIT orders require a valid price greater than 0.")

    return True