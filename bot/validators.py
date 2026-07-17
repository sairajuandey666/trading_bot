def validate_order(symbol, side, order_type, quantity, price=None):
    # Validate symbol
    if not symbol:
        raise ValueError("Symbol is required.")

    # Validate side
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL.")

    # Validate order type
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT.")

    # Validate quantity
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    # LIMIT orders require price
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")

        if price <= 0:
            raise ValueError("Price must be greater than zero.")